"""Bounded offline F07 collection recovery. Not the paused general resolver."""
import argparse
import json
import subprocess
from pathlib import Path, PurePosixPath
from evidence_validator import load_document, record_errors, schema_errors

FIELDS = ('completed','in_progress','pending','decisions','blockers','entries','evidence_refs')
HERE = Path(__file__).parent

class Recovery:
    def __init__(self, root, revision=None):
        self.root = Path(root).resolve()
        self.revision = revision
        self.cache = {}
        self.folder_cache = {}
        self.loaded_entries = {}
        self.reads = self.bytes = self.listings = 0
        self.bundle = load_document((HERE/'candidate-schemas.yaml').read_text())

    def git(self, *args):
        return subprocess.check_output(['git','-C',str(self.root),*args], stderr=subprocess.PIPE)

    def path(self, parent, ref):
        if ref.get('repository') or ref.get('branch'):
            raise ValueError('Cross-scope reference unsupported in offline recovery')
        raw = ref['path']
        p = PurePosixPath(raw)
        if p.is_absolute() or '..' in p.parts or not raw or raw == '.':
            raise ValueError('Invalid scoped path: '+raw)
        result = str(PurePosixPath(parent).parent / p)
        if any((self.root / p).is_symlink() for p in [PurePosixPath(result), *PurePosixPath(result).parents]):
            raise ValueError('Symlink path prohibited')
        if not (self.root/result).resolve().is_relative_to(self.root):
            raise ValueError('Path escapes scope')
        return result, ref.get('revision') or self.revision

    def read(self, path, rev):
        # Cache only immutable revisions; worktree reads are always fresh.
        key = (rev,path)
        if rev and key in self.cache:
            return self.cache[key]
        if rev:
            if len(rev)!=40 or any(c not in '0123456789abcdef' for c in rev):
                raise ValueError('Exact revision required')
            mode = self.git('ls-tree',rev,'--',path).decode().split()
            if not mode or mode[0] not in ('100644','100755'):
                raise ValueError('Not a regular tracked file: '+path)
            data = self.git('show',rev+':'+path)
        else:
            p = self.root/path
            if p.is_symlink() or not p.is_file():
                raise ValueError('Missing or nonregular file: '+path)
            data = p.read_bytes()
        self.reads += 1; self.bytes += len(data)
        text = data.decode('utf-8')
        if rev: self.cache[key] = text
        return text

    def members(self, path, rev):
        key = (rev,path)
        if rev and key in self.folder_cache: return self.folder_cache[key]
        self.listings += 1
        if rev:
            rows = self.git('ls-tree',rev,path+'/').decode().splitlines()
            names = []
            for row in rows:
                meta,name = row.split('\t',1)
                if meta.split()[0] not in ('100644','100755'):
                    raise ValueError('Nonregular folder member: '+name)
                names.append(name)
        else:
            folder = self.root/path
            if folder.is_symlink() or not folder.is_dir():
                raise ValueError('Missing folder: '+path)
            names = [str(p.relative_to(self.root)) for p in folder.iterdir()]
        if not names: raise ValueError('Empty folder: '+path)
        names = sorted(names)
        if rev: self.folder_cache[key] = names
        return names

    def collection(self, field, value, parent, rev, chain=()):
        if isinstance(value,list): return value
        ref = value['ref']
        path, target = self.path(parent,ref)
        target = ref.get('revision') or rev
        key = (target,path)
        if key in chain: raise ValueError('Collection cycle: '+str(chain+(key,)))
        folder = ref['path'].endswith('/')
        if folder and PurePosixPath(path).name != field:
            raise ValueError('Folder must match collection name: '+field)
        paths = self.members(path,target) if folder else [path]
        result = []
        for member in paths:
            source = self.read(member,target)
            if len(source.encode()) > 4000: raise ValueError('Oversized collection member: '+member)
            part = load_document(source)
            if isinstance(part,dict) and set(part)=={field}: part=part[field]
            if isinstance(part,dict):
                if set(part)-{'ref','load'} or 'ref' not in part:
                    raise ValueError('Malformed collection reference: '+member)
                part = self.collection(field,part,member,target,chain+(key,))
            if not isinstance(part,list):
                raise ValueError('Collection member must contain a list: '+member)
            result.extend(part)
        return result

    def recover(self, path='PROGRESS.yaml', all_fields=False):
        source=self.read(path,self.revision)
        errors=record_errors(self.bundle,'F07',source)
        if errors: raise ValueError(str(errors))
        record=load_document(source)
        for field in FIELDS:
            value=record.get(field)
            if isinstance(value,dict) and (all_fields or value.get('load')=='IMMEDIATE'):
                record[field]=self.collection(field,value,path,self.revision)
        errors=schema_errors(self.bundle['forms']['F07'],record)
        if errors: raise ValueError(str(errors))
        for entry in record.get('entries',[]) if isinstance(record.get('entries'),list) else []:
            if entry.get('load')=='IMMEDIATE':
                ref=entry['ref']; target,rev=self.path(path,ref)
                if target==path and rev==self.revision: raise ValueError('Immediate self reference')
                for member in self.members(target,rev) if ref['path'].endswith('/') else [target]:
                    self.loaded_entries[(rev,member)] = self.read(member,rev)
        return record

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('--revision')
    parser.add_argument('--all',action='store_true')
    args=parser.parse_args()
    r=Recovery(args.root,args.revision)
    record = r.recover(all_fields=args.all)
    print(json.dumps({'record':record,'loaded_entries':[{'revision':rev,'path':path,'content':content} for (rev,path),content in r.loaded_entries.items()],'reads':r.reads,'bytes':r.bytes,'listings':r.listings},indent=2))
