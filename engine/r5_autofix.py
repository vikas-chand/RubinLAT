"""Protected definition/call-site boundaries for R5 in shared plumbing."""
import ast
import difflib
import re
from pathlib import Path

HOOK = re.compile(r'\br5(?:_|\b)|\bR5|legacy_gcn_poll|trigger_clock|schedule_parser|daemon_parser|--live|[\x27\"](?:daemon|schedule)[\x27\"]')
INDIRECT = re.compile(r'__import__|__builtins__|__globals__|__dict__|__getattribute__|__getattr__|__subclasses__|__bases__|__mro__|__class__|sys\s*\.\s*modules|importlib|\b(?:getattr|setattr|delattr|vars|globals|locals|exec|eval)\s*\(')


def protected_edit(name,before,after):
    if name in ('engine/supervisor.py','engine/product_render.py'): return before!=after
    def regions(text):
        tree=ast.parse(text);lines=text.splitlines();protected=set()
        def mark(a,b): protected.update(range(a-1,b))
        if name=='engine/ledger.py':
            # Module-level bindings and monkeypatches affect inherited methods too.
            for node in tree.body:
                if not isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                    mark(node.lineno,node.end_lineno)
        if name=='engine/rubinlat_orcus.py':
            for node in tree.body:
                if isinstance(node,ast.If): mark(node.lineno,node.end_lineno)  # exit mapping
                if isinstance(node,ast.FunctionDef) and node.name=='main':
                    for statement in node.body:
                        # Parser/prologue and dispatch order are protected. Existing
                        # legacy branch bodies retain the narrower call-site rule.
                        if isinstance(statement,ast.If):
                            first=min((x.lineno for x in statement.body),default=statement.end_lineno+1)
                            mark(statement.lineno,first-1)
                        else: mark(statement.lineno,statement.end_lineno)
        for node in ast.walk(tree):
            if isinstance(node,(ast.Import,ast.ImportFrom)): mark(node.lineno,node.end_lineno)
            if isinstance(node,ast.ClassDef) and node.name=='Ledger' and name=='engine/ledger.py':
                mark(node.lineno,node.end_lineno)
            if isinstance(node,ast.Attribute) and (node.attr.startswith('__') or node.attr in
                ('modules','_getframe','f_globals','f_locals','f_builtins','gi_frame','ag_frame','cr_frame','live','set_defaults')):
                mark(node.lineno,node.end_lineno)
            if isinstance(node,ast.keyword) and node.arg=='live': mark(node.lineno,node.end_lineno)
            if not isinstance(node,ast.stmt): continue
            children=[]
            for field in ('body','orelse','finalbody'):
                children.extend(x for x in getattr(node,field,[]) if isinstance(x,ast.stmt))
            children.extend(h for h in getattr(node,'handlers',[]))
            own=set(range(node.lineno-1,node.end_lineno))
            for child in children: own.difference_update(range(child.lineno-1,child.end_lineno))
            if HOOK.search('\n'.join(lines[i] for i in sorted(own))): protected.update(own)
            # Guards deciding whether an R5 call executes are protected, without
            # protecting unrelated legacy siblings in the same if/elif chain.
            if isinstance(node,(ast.If,ast.For,ast.While,ast.With)) and HOOK.search('\n'.join(lines[node.lineno-1:node.end_lineno])):
                first=min((x.lineno for x in getattr(node,'body',[])),default=node.end_lineno+1)
                mark(node.lineno,first-1)
        return lines,protected
    old,old_protected=regions(before);new,new_protected=regions(after)
    for tag,a,b,c,d in difflib.SequenceMatcher(a=old,b=new,autojunk=False).get_opcodes():
        if tag=='equal': continue
        if set(range(a,b))&old_protected or set(range(c,d))&new_protected: return True
        if INDIRECT.search('\n'.join(new[c:d])): return True
    return False
