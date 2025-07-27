from metainfo import Schema, Attribute, Relation, LACE, LACE_P
import trans_utils
from example_schema import get_schema

from trans_utils import  get_sim_pairs, get_atom_vars, locate_body_var,get_atom_pred, get_atoms, DEF_OPERA_PAT
import re
import utils
from logger import logger
import copy

from abc import abstractmethod


UB = 0
LB = 1
CACHE_DIR = './cache/lacep'
# max cardinality/support  min falsified soft merges/soft rule violations
CARD_CRITERIA = {"maxcard","maxs","minvio","minsvio"}
# max set merges/support min falsified soft merges/soft rule violations
SET_CRITERIA = {"maxsol","minvios","maxss","minsvios"}

#
ACTIVE_CHOICE_OBJ = """{eqo(X,Y)} :- activeo(X,Y)."""
ACTIVE_CHOICE_OBJ_TER = """{eqo(X,Y,R)} :- activeo(X,Y,R)."""
ACTIVE_CHOICE_VAL = """{eqv(X,T1,Y,T2)} :- activev(X,T1,Y,T2)."""

ACTIVE_CHOICE_MINSV_OBJ = """{eqo(X,Y,I); neqo(X,Y,I)}=1 :- activeo(X,Y,I)."""
ACTIVE_CHOICE_MINSV_OBJ_TER = """{eqo(X,Y,R,I); neqo(X,Y,R,I)}=1 :- activeo(X,Y,R,I)."""
ACTIVE_CHOICE_MINV_OBJ = """{eqo(X,Y); neqo(X,Y)}=1 :- activeo(X,Y)."""
ACTIVE_CHOICE_MINV_OBJ_TER = """{eqo(X,Y,R); neqo(X,Y,R)}=1 :- activeo(X,Y,R)."""
ACTIVE_CHOICE_MAXS_OBJ = """{eqo(X,Y,I)} :- activeo(X,Y,I)."""
ACTIVE_CHOICE_MAXS_OBJ_TER = """{eqo(X,Y,R,I)} :- activeo(X,Y,R,I)."""


ACTIVE_CHOICE_MAXS_VAL = """{eqv(X,T1,Y,T2,I)} :- activev(X,T1,Y,T2,I)."""
ACTIVE_CHOICE_MINSV_VAL = """{eqv(X,T1,Y,T2,I); neqv(X,T1,Y,T2,I)}=1 :- activev(X,T1,Y,T2,I)."""
ACTIVE_CHOICE_MINV_VAL = """{eqv(X,T1,Y,T2); neqv(X,T1,Y,T2)}=1 :- activev(X,T1,Y,T2)."""




#
MAX_SUPPORT_OBJ = '#maximize{W@1,X,Y,I:w(X,Y,I,W)}.'
MAX_SUPPORT_OBJ_TER = '#maximize{W@1,X,Y,R,I:w(X,Y,R,I,W)}.'
MAX_SUPPORT_VAL = '#maximize{W@1,X,T1,Y,T2,I:w(X,T1,Y,T2,I,W)}.'

MAX_CARD_OBJ = f'#maximize{{1@1,X,Y: eqo(X,Y)}}.'
MAX_CARD_OBJ_TER = f'#maximize{{1@1,X,Y,R: eqo(X,Y,R)}}.'
MAX_CARD_VAL = f'#maximize{{1@1,X,T1,Y,T2: eqv(X,T1,Y,T2)}}.'


MIN_SOFTVIO_OBJ = '#minimize{1@1,X,Y,I:neqo(X,Y,I)}.'
MIN_SOFTVIO_OBJ_TER = '#minimize{1@1,X,Y,R:neqo(X,Y,R,I)}.'
MIN_SOFTVIO_VAL = '#minimize{1@1,X,T1,Y,T2,R:neqv(X,T1,Y,T2,R)}.'

MIN_NEQ_OBJ = '#minimize{1@1,X,Y: activeo(X,Y), not eqo(X,Y)}.'
MIN_NEQ_OBJ_TER = '#minimize{1@1,X,Y,R: activeo(X,Y,R), not eqo(X,Y,R)}.'
MIN_NEQ_VAL = '#minimize{1@1,X,T1,Y,T2:activev(X,T1,Y,T2), not eqv(X,T1,Y,T2)}.'


## heuristic
# minimal soft violation
HEURISTIC_MINVP_OBJ = f"""
#heuristic neqo(X,Y,I). [1,false]"""
HEURISTIC_MINVP_OBJ_TER = f"""
#heuristic neqo(X,Y,R,I). [1,false]"""

HEURISTIC_MINVP_VAL = f"""
#heuristic neqv(X,T1,Y,T2,R). [1,false]"""

# minimal falsified soft merges
HEURISTIC_MINV_OBJ = """
#heuristic neqo(X,Y). [1,false]"""
HEURISTIC_MINV_OBJ_TER = """
#heuristic neqo(X,Y,R). [1,false]"""

HEURISTIC_MINV_VAL = """
#heuristic neqv(X,T1,Y,T2). [1,false]"""

# maximal support
HEURISTIC_MAXS_C_OBJ = f"""
#heuristic w(X,Y,I,1). [1,true]"""
# w/4 c1, c2, rel_id, rule_id, weight
HEURISTIC_MAXS_C_OBJ_TER = f"""
#heuristic w(X,Y,R,I,1). [1,true]"""
HEURISTIC_MAXS_C_VAL = f"""
#heuristic w(X,T1,Y,T2,I,1). [1,true]"""

# maximal merges
HEURISTIC_MAXE_S_OBJ = f"""
#heuristic eqo(X,Y). [1,true]"""
HEURISTIC_MAXE_S_OBJ_TER = f"""
#heuristic eqo(X,Y,R). [1,true]"""
HEURISTIC_MAXE_S_VAL = f"""
#heuristic eqv(X,T1,Y,T2). [1,true]"""


EQUIV_LBL_CELL_SET = f'val(T1,I1,V) :- eqv(T1,I1,T2,I2,I), proj(T2,I2,V).'
EQUIV_LBL_CELL_SET_TER = f'val(T1,I1,V) :- eqv(T1,I1,T2,I2,I), proj(T2,I2,V).'

def get_default_tup(rel:Relation)-> list:
    # print(rel.name,len(rel.attrs))
    return ['_' for a in rel.attrs]


def is_check_constraint(constraint:str, schema:Schema)-> str:
    _,b_literals = trans_utils.get_rule_parts(constraint)
    rel_count = 0
    for _,bl in enumerate(b_literals):
        if bl.startswith( trans_utils.DEFAULT_NEG) :
            bl = bl.replace( trans_utils.DEFAULT_NEG,'').strip()
        b_pred = get_atom_pred(bl)
        if not utils.is_empty(b_pred) and schema.rel_index(b_pred):
            rel_count+=1
        if rel_count==1:
            return b_pred


def get_null_positions(constraint:str, schema:Schema) -> dict[tuple,set[tuple]]:
    rel_name = is_check_constraint(constraint,schema)
    if not rel_name: return None
    else:
        _,b_literals = trans_utils.get_rule_parts(constraint)
        not_null_vars = list()
        builtin_conjuncts = list()
        # get all positions that are expected to be null
        for _,bl in enumerate(b_literals):
            var = trans_utils.match_not_null_var(bl)
            if not utils.is_empty(var):
                not_null_vars.append(var)
            else:
        # get the conjuncts of conditions for the null positions
                if bl.startswith( trans_utils.DEFAULT_NEG) :
                    bl = bl.replace( trans_utils.DEFAULT_NEG,'').strip()
                b_pred = get_atom_pred(bl)
                if b_pred != rel_name:
                    builtin_vars = trans_utils.match_builtin_vars(bl)
                    if builtin_vars != None:
                        v1 = builtin_vars[0]
                        v2 = builtin_vars[2]
                        if re.match(trans_utils.SINGLE_VAR_PAT,v1):
                            v1 = trans_utils.locate_body_var_pos(v1,constraint.split(trans_utils.IMPLY,1)[1])[1]
                        if re.match(trans_utils.SINGLE_VAR_PAT,v2):
                            v2 = trans_utils.locate_body_var_pos(v2,constraint.split(trans_utils.IMPLY,1)[1])[1]
                        builtin_triple = (v1,builtin_vars[1],v2)
                        builtin_conjuncts.append(builtin_triple)
        
        if len(not_null_vars) >0:
            null_pos_dict = {n:builtin_conjuncts for n in not_null_vars}
            return null_pos_dict
        
def get_null_processed():
    # iterate constraints
        # if is check constaints
            # get the collection of null pos and conjuncts
    # -> to continue checking while translating
    pass


def add_dom_val(attribute:Attribute,val,ter = False, escape = False):
    if escape:
        val = utils.escape_old(val,attribute.data_type == Attribute.CAT_SEQ) if not utils.is_empty(val) else trans_utils.DF_EMPTY 
    else: 
        val = utils.escape(val,attribute.data_type == Attribute.CAT_SEQ) if not utils.is_empty(val) else trans_utils.DF_EMPTY 
    const_type = [Attribute.NUM, Attribute.IDS]
    # print(attribute.name,attribute.data_type)
    if attribute.data_type not in const_type and val!=trans_utils.DF_EMPTY:
        val = f'"{val}"' if ter or attribute.type!=Attribute.O_MERGE else f'"{attribute.id}:{val}"'
    if not isinstance(val,str):
        val = str(int(val))
    return val


def get_body_desc(schema:Schema, body_literals, ter=False) -> tuple[str,str]:
    eq_desc_list = {}
    merge_literals = [l for l in body_literals if l.startswith(trans_utils.EQ_PRED)]
    # get relation and attributes
    # for eqs
    ## if ternary, take attribute id and its relation
    for m in merge_literals:
        m_vars = trans_utils.get_atom_vars(atom=m)
        if ter:
            attr_id = m_vars[2]
            attr = schema.attr_index(id=int(attr_id))
            m_desc = f'{attr.rel_name}.{attr.name} (%,%) are merged'
            m_vars_str = ','.join(m_vars[:-1]) # do not join the compatiable attribute id
            
        else:    ## else locate the vars,       
            ### index the var in the predicate, 
            pred,index =trans_utils.locate_body_var_from_literals(m_vars[0],body_literals) 
            ##### find the relation with predicate name 
            rel = schema.rel_index(r_name=pred)
            ##### and use the index to get attribute
            attr_name = rel.attrs[index].name
            m_desc = f'{rel.name}.{attr_name} (%,%) are merged'
            m_vars_str = ','.join(m_vars)
            
        if m_vars_str not in eq_desc_list:
                eq_desc_list[m_vars_str] = m_desc
                
        # for equalities and the same var
    equality_literals = [l for l in body_literals if utils.EQUATE_PAT.match(l)]
    for el in equality_literals:
        el_vars = el.split('=')
        ### index the var in the predicate, 
        pred,index =trans_utils.locate_body_var_from_literals(el_vars[0],body_literals) 
        # TODO: to allow equality on different relations
        ##### find the relation with predicate name 
        rel = schema.rel_index(r_name=pred)
        ##### and use the index to get attribute
        attr_name = rel.attrs[index].name
        el_desc = f'{rel.name}.{attr_name} (%,%) are equal'
        el_vars_str = ','.join(el_vars)
        if el_vars_str not in eq_desc_list:
                eq_desc_list[el_vars_str] = el_desc
    # the same var
    vars = []
    #print(body_literals)
    for bl in body_literals:
        #print(bl)
        if not bl.startswith(trans_utils.EQ_PRED) and not bl.startswith('empty') and not bl.startswith(trans_utils.DEFAULT_NEG) and not '=' in bl and not '!=' in bl:
            #print(bl)
            bl_vars = trans_utils.get_atom_vars(bl)
            vars+= bl_vars
    join_vars = set()
    dup = set()
    for v in vars:
        if v in dup:
            join_vars.add(v)
        else:
            dup.add(v)
    
    for jv in join_vars:
        #pred,index = locate_body_var(jv,body)
        pred,index =trans_utils.locate_body_var_from_literals(jv,body_literals) 
        rel = schema.rel_index(r_name=pred)
        attr_name = rel.attrs[index].name
        jv_desc = f'{rel.name}.{attr_name} (%) is joined'
        if jv not in eq_desc_list:
                eq_desc_list[jv] = jv_desc
    
    # inequality descriptions (only in denials)
    ineq_desc_list = {}
    not_merge_literals = [m for m in body_literals if m.startswith(trans_utils.DEFAULT_NEG) and f'{trans_utils.EQ_PRED}(' in m]
    for m in not_merge_literals:
        m_vars = trans_utils.get_atom_vars(atom=m)
        if ter:
            attr_id = m_vars[2]
            attr = schema.attr_index(id=int(attr_id))
            nm_desc = f'{attr.rel_name}.{attr.name} (%,%) are not merged'
            nm_vars_str = ','.join(m_vars[:-1]) # do not join the compatiable attribute id
            
        else:    ## else locate the vars,       
            ### index the var in the predicate, 
            #pred,index = locate_body_var(m_vars[0],body)
            pred,index =trans_utils.locate_body_var_from_literals(m_vars[0],body_literals) 
            ##### find the relation with predicate name 
            rel = schema.rel_index(r_name=pred)
            ##### and use the index to get attribute
            attr_name = rel.attrs[index].name
            nm_desc = f'{rel.name}.{attr_name} (%,%) are not merged'
            nm_vars_str = ','.join(m_vars)
            
        if nm_vars_str not in ineq_desc_list:
                ineq_desc_list[nm_vars_str] = nm_desc
            
            
    neq_literals = [m for m in body_literals if len(m.split('!=')) == 2 ]    
    for nel in neq_literals:
        nel_vars = nel.split('!=')
        ### index the var in the predicate, 
        pred,index =trans_utils.locate_body_var_from_literals(nel_vars[0],body_literals) 
        #pred,index = locate_body_var(nel_vars[0],body)
        # TODO: to allow equality on different relations
        ##### find the relation with predicate name 
        rel = schema.rel_index(r_name=pred)
        ##### and use the index to get attribute
        attr_name = rel.attrs[index].name
        nel_desc = f'{rel.name}.{attr_name} (%,%) are not equal'
        nel_vars_str = ','.join(nel_vars)
        if nel_vars_str not in ineq_desc_list:
                ineq_desc_list[nel_vars_str] = nel_desc
                
    eq_desc = [v for _,v in eq_desc_list.items()]
    ineq_desc = [v for _,v in ineq_desc_list.items()]
    desc = ','.join(eq_desc)+' but ' + ','.join(ineq_desc) if len(ineq_desc) >0 else ','.join(eq_desc)
    desc_vars = ','.join([','.join(list(eq_desc_list.keys())), ','.join(list(ineq_desc_list.keys()))])
    return (desc,desc_vars)


def transform_lacep_rule(r:str,schema:Schema,eqo_pred:str=trans_utils.EQO_PRED,anonym=False):
    intersect_list = []
    r = r.split(trans_utils.IMPLY,1)
    h = r[0]
    # get rule bodies
    b = r[1]
    b = b[:-1]
    b_literals = trans_utils.get_body_literals(b)
    b_literals_cp = b_literals.copy()
    ## to deal with constants
    b_literals_cp = b_literals.copy()
    b_const_lits = list()
    for i,bl in enumerate(b_literals_cp):
        ## atoms 
        if not bl.startswith(trans_utils.DEFAULT_NEG) \
            and not bl.startswith('empty') and not bl.startswith(trans_utils.SIM_PRED) and not utils.is_empty(trans_utils.get_atom_pred(bl)):
            b_pred = trans_utils.get_atom_pred(bl)
            # print(b_pred)
            b_args = trans_utils.extract_arguments(bl)
            # print(b_pred,b_args)
            for q, ag in enumerate(b_args.copy()):
                if trans_utils.match_constant(ag):
                    b_args[q] = f'L{str(i)}A{str(q)}' 
                    b_literals[i] = utils.get_atom(b_pred,tuple(b_args))
                    b_rel = schema.rel_index(b_pred)
                    # print(len(b_rel.attrs),q)
                    var_attr = b_rel.attrs[q]
                    if var_attr.type == Attribute.O_MERGE:
                        b_const_literal = f'{eqo_pred}({b_args[q]},{ag})'
                    elif var_attr.type == Attribute.V_MERGE:
                        b_const_literal = f'{trans_utils.VAL_PRED}({b_args[0]},{str(q)},{ag})'
                    else:
                        b_const_literal = f'{b_args[q]}={ag}'
                    b_const_lits.append(b_const_literal)
                
    # find joins in the rule bodies
    body_joins_dict = trans_utils.get_body_joins(b_literals)
    # print(body_joins_dict)
    for var, count in body_joins_dict.items():
        var_attr_pos = trans_utils.locate_body_var(var,b)
        #print(var_attr_pos)
        rel = schema.rel_index(var_attr_pos[0])
        #[print(a) for a in rel.attrs]
        var_attr = rel.attrs[var_attr_pos[1]]
        # print(rel)
        # print(var_attr)
        if var_attr.type == Attribute.O_MERGE or var_attr.type == Attribute.V_MERGE:
            # new a fresh variable starting from the second occurance,
            fresh_vars = [f'{var}{str(i+1)}' for i in range(count)]
            fresh_vars[0] = var # keep a copy as the same variable as before, in case the variable occurs in inequality atoms
            fresh_vars_index = 0  
            # replace the var with fresh vars
            for i,bl in enumerate(b_literals_cp):
                if re.match(trans_utils.REL_PAT,bl):
                    b_pred = get_atom_pred(bl)
                    b_atom_vars = trans_utils.get_atom_vars(b_literals[i])
                    if var in b_atom_vars:
                        #print(bl)
                        # print(len(fresh_vars),fresh_vars_index)
                        b_atom_vars[b_atom_vars.index(var)] = f'{fresh_vars[fresh_vars_index]}'
                        fresh_vars_index+=1
                        new_bl = utils.get_atom(pred_name=b_pred,tup=tuple(b_atom_vars))
                        # print(i,new_bl)
                        b_literals[i] = new_bl
                        # print(b_literals)
            print(fresh_vars)
        # if it is a join on eqo merge variables
        if var_attr.type == Attribute.O_MERGE:
            # print(var_attr.name)
            # otherwise, new another copy as common variable VC, then for each of the variables newed previously, append eq(X',XC) to the rule body.
            if count>2:
               
                #common_var = f'{var}{str(count+1)}'# ?? why count + 1?
                common_var = f'{var}{str(count)}'
                print(common_var)
                for fv in fresh_vars:
                    if fv != common_var:
                        eqo = f'{eqo_pred}({fv},{common_var})'
                        b_literals.append(eqo)
            # if no more than 2, append directly a eqo(X,X'), 
            elif count == 2:
                eqo = f'{eqo_pred}({fresh_vars[0]},{fresh_vars[1]})'
                b_literals.append(eqo)
        # if it is a join on eqv variables
        elif var_attr.type == Attribute.V_MERGE:
            # print(var_attr)
            # locates all occurances of v in the rule body (tid,position), 
            occurances = trans_utils.locate_body_var_pos_all(var,b)
            prj_idx = len(b_literals)
            proj_var = f'PRJ{str(prj_idx)}'
            for j, (t,p) in enumerate(occurances):
                # eq_pos = f'{t}{str(j)},POS{str(j)}'
                # equivalently
                #print(occurances)
                valv = f'{trans_utils.VAL_PRED}({t},{str(p)},{proj_var})'
                #  print(valv)
                b_literals.append(valv)
                # generate new pair of variables (tid',i') and make a new atom eqv(tid,i, tid',i')
                #eqv = f'{EQV_PRED}({t},{str(p)},{eq_pos})'
                #b_literals.append(eqv)
                # new a common intersection variable v
                # generate for the tuple location a proj value atom proj(tid',i', v)
                #projv = f'{PROJ_PRED}({eq_pos},{proj_var})'
                #b_literals.append(projv)
            b_literals.append(f'{trans_utils.DEFAULT_NEG} empty({proj_var})') # intersect cannot be empty
        else:
            if not utils.is_empty(h):
                # print(f'{trans_utils.DEFAULT_NEG} empty({var})')
                # print(b_literals)
                # pred, pos = trans_utils.locate_body_var_from_literals(var)
                non_empty_atom = f'{trans_utils.DEFAULT_NEG} empty({var})'
                if not trans_utils.is_required_empty_var(var,body_literals=b_literals) and non_empty_atom not in b_literals:
                    b_literals.append(f'{trans_utils.DEFAULT_NEG} empty({var})') # intersect cannot be empty
    # considered as singleton set for those do not participate merges, and keep same variable join unchanged
    # make changes on similarity atoms and inequalities
    # [2024-11-20] only make change on value merge attributes
    for i,bl in enumerate(b_literals_cp):
        if re.match(trans_utils.REL_PAT,bl) and trans_utils.get_atom_pred(bl) == trans_utils.SIM_PRED:
            sim_vars = trans_utils.get_atom_vars(bl)
            # print(sim_vars)
            sim_x_pos_rel = trans_utils.locate_body_var_from_literals(sim_vars[0],b_literals_cp)
            sim_y_pos_rel = trans_utils.locate_body_var_from_literals(sim_vars[1],b_literals_cp)
            sim_x_pos_tid = trans_utils.locate_body_var_from_literals_tid(sim_vars[0],b_literals_cp)
            sim_y_pos_tid = trans_utils.locate_body_var_from_literals_tid(sim_vars[1],b_literals_cp)
            #print(sim_y_pos)
            sim_x_attr = schema.rel_index(sim_x_pos_rel[0]).attrs[sim_x_pos_rel[1]]
            sim_y_attr = schema.rel_index(sim_y_pos_rel[0]).attrs[sim_y_pos_rel[1]]
            if sim_x_attr.type ==  sim_y_attr.type == Attribute.V_MERGE:
                fresh_sim_x = f'{sim_vars[0]}{str(i)}'
                fresh_sim_y = f'{sim_vars[1]}{str(i)}'
                sim_vars[0] = fresh_sim_x
                sim_vars[1] = fresh_sim_y
                fresh_sim_atom = utils.get_atom(trans_utils.SIM_PRED,tuple(sim_vars))
                b_literals[i] = fresh_sim_atom
                # print(sim_x_pos, sim_y_pos)
                valvx = f'{trans_utils.VAL_PRED}({sim_x_pos_tid[0]},{sim_x_pos_tid[1]},{fresh_sim_x})'
                valvy =  f'{trans_utils.VAL_PRED}({sim_y_pos_tid[0]},{sim_y_pos_tid[1]},{fresh_sim_y})'
                b_literals.append(valvx)
                b_literals.append(valvy)
            # print(b_literals)
        
        elif utils.is_empty(h) and trans_utils.NOT_EQUAL in bl:
            
            # for each pair of the positions (T,p) (T',p') evaluated on negated eqv
            # add the rule i(T,p,T,p'):- val(T,p,V), val(T,p',V).
            # to indicate the intersection is not empty 
            inequated_vars = [v.strip() for v in bl.split(trans_utils.NOT_EQUAL)]
            #print(inequated_vars)
            # check attribute type
            #print(inequated_vars)
            rel_pos = trans_utils.locate_body_var(inequated_vars[0],b)
            ineq_attr = schema.rel_index(rel_pos[0]).attrs[rel_pos[1]]
            #print(ineq_attr.name,ineq_attr.type)
            #print(rel_pos)
            #[print(c,a.name) for c,a in  enumerate(self.schema.rel_index(rel_pos[0]).attrs)]
            #print(ineq_attr.name)
            if ineq_attr.type == Attribute.O_MERGE:
                
                ineqo = f'{trans_utils.DEFAULT_NEG} {trans_utils.EQO_PRED}({inequated_vars[0]},{inequated_vars[1]})'
                b_literals[i] = ineqo
            elif ineq_attr.type == Attribute.V_MERGE:
                # print('+++++++++')
                ineq_rel1 =schema.rel_index(rel_pos[0])
                rel_pos2 = trans_utils.locate_body_var(inequated_vars[1],b)
                ineq_rel1 =schema.rel_index(rel_pos[0])
                ineq_rel2 = schema.rel_index(rel_pos2[0])
                rel1_tup = get_default_tup(ineq_rel1)
                rel2_tup = get_default_tup(ineq_rel2)
                count = 0
                for k in range(len(rel1_tup)):
                    rel1_tup[k] = f'V{str(count)}'
                    count+=1
                for k in range(len(rel2_tup)):
                    rel1_tup[k] = f'V{str(count)}'
                    count+=1

                #ineq_rel1.
                eq_pos_x = trans_utils.locate_body_var_pos(inequated_vars[0],b)
                eq_pos_y = trans_utils.locate_body_var_pos(inequated_vars[1],b)
                rel1_tup[0] = eq_pos_x[0]
                rel2_tup[0] = eq_pos_y[0]
                
                rel1_atom = utils.get_atom(ineq_rel1.name,rel1_tup)
                rel2_atom = utils.get_atom(ineq_rel2.name,rel2_tup)
                #fresh_pos_x = f'{eq_pos_x[0]}X{str(i)}, POSX{str(i)}'
                #fresh_pos_y = f'{eq_pos_y[0]}Y{str(i)}, POSY{str(i)}'
                fresh_neq_x = f'PRJX{str(i)}'
                fresh_neq_y = f'PRJY{str(i)}'
                #eqvx = f'{EQV_PRED}({eq_pos_x[0]}, {str(eq_pos_x[1])}, {eq_pos_x[0]}X{str(i)}, POSX{str(i)})'
                #eqvy = f'{EQV_PRED}({eq_pos_y[0]}, {str(eq_pos_y[1])}, {eq_pos_y[0]}Y{str(i)}, POSY{str(i)})'
                #projx = f'{PROJ_PRED}({fresh_pos_x}, PRJX{str(i)})'
                #projy = f'{PROJ_PRED}({fresh_pos_y}, PRJY{str(i)})'
                eqvalvx = f'{trans_utils.VAL_PRED}({eq_pos_x[0]},{str(eq_pos_x[1])},{fresh_neq_x})'
                eqvalvy =  f'{trans_utils.VAL_PRED}({eq_pos_y[0]},{eq_pos_y[1]},{fresh_neq_x})'
                is_intersected = f'i({eq_pos_x[0]},{str(eq_pos_x[1])},{eq_pos_y[0]},{str(eq_pos_y[1])})'
                is_intersected_b = [eqvalvx, eqvalvy, f'{trans_utils.DEFAULT_NEG} empty({fresh_neq_x})', rel1_atom, rel2_atom]
                is_intersected_r = trans_utils.make_normal_rule(is_intersected,is_intersected_b) 
                # f'{is_intersected} {trans_utils.IMPLY} {eqvalvx},{eqvalvy}, {trans_utils.DEFAULT_NEG} empty({fresh_neq_x}).'
                intersect_list.append(is_intersected_r)
                missing_interesect_literals = [f'{trans_utils.DEFAULT_NEG} {is_intersected}', eqvalvx, f'{trans_utils.VAL_PRED}({eq_pos_y[0]},{eq_pos_y[1]},{fresh_neq_y})', 
                                                f'{trans_utils.DEFAULT_NEG} empty({fresh_neq_x})', f'{trans_utils.DEFAULT_NEG} empty({fresh_neq_y})']
                if rel_pos == rel_pos2:
                    missing_interesect_literals.append(f'{eq_pos_x[0]} {trans_utils.NOT_EQUAL} {eq_pos_y[0]}')
                
                #new_literals = [missing_interesect_literal]
                # new_literals = [eqvx,eqvy,projx,projy]
                b_literals+=missing_interesect_literals
                b_literals[i] = ''
                for j,l in enumerate(b_literals):
                    if f'not empty({inequated_vars[0]})' in l or f'not empty({inequated_vars[1]})' in l:
                        b_literals[j] = '' 
    b_literals = utils.remove_empty_strings(b_literals)
    b_literals+=b_const_lits
    new_r = trans_utils.make_normal_rule(h,b_literals)
    print('is anonym', anonym)
    if  anonym:
        
        new_r = trans_utils.anonymise_body(new_r)
        # if utils.is_empty(h):
        #     distinguished_vars = trans_utils.get_distinguished_vars(b_literals)
        # else:
        #     distinguished_vars = trans_utils.get_distinguished_vars([h]+b_literals)

        # new_body_lit_cp = b_literals.copy()
        # for i,bl in enumerate(new_body_lit_cp):
        #     if bl.startswith(trans_utils.DEFAULT_NEG) :
        #         # print(b_pred)
        #         bl = bl.replace(trans_utils.DEFAULT_NEG,'').strip()
        #     b_pred = trans_utils.get_atom_pred(bl)
        
        #     if not utils.is_empty(b_pred):
        #         b_vars = trans_utils.get_atom_vars(bl)
        #         for j,bv in enumerate(b_vars.copy()):
        #             if bv in distinguished_vars:
        #                 b_vars[j] = trans_utils.ANOMY_VAR
        #         anonmyed_bl = utils.get_atom(b_pred,tuple(b_vars))
        #         if b_literals[i].startswith(trans_utils.DEFAULT_NEG): anonmyed_bl= f'{trans_utils.DEFAULT_NEG} {anonmyed_bl}'
        #         b_literals[i] = anonmyed_bl
                    
        # new_b = ','.join(b_literals)
        # new_r = f'{h}{trans_utils.IMPLY}{new_b}{trans_utils.DOT}'
        intersect_list = [trans_utils.anonymise_body(inter) for inter in intersect_list]
    return new_r,intersect_list



def get_trace_rule_desc(schema:Schema, rule:str,ter=False)-> str:
        h,body_literals = trans_utils.get_rule_parts(rule)
        h_vars = get_atom_vars(h)
        h_var_loc1 = trans_utils.locate_body_var_from_literals(h_vars[0],body_literals)
        h_var_loc2 = trans_utils.locate_body_var_from_literals(h_vars[1],body_literals)
        head_desc = f'{h_var_loc1[0]} and {h_var_loc2[1]} are merged '
        body_desc = get_body_desc(schema,body_literals)
        r_annotation = f'{trans_utils.ANTD_TRACE_RULE} {{"{head_desc} because {body_desc[0]}",{body_desc[1]}}}.'
        return r_annotation
       
def get_ternary_merge(schema:Schema,atom:str,body)->str:
        pred = get_atom_pred(atom)
        # print(pred)
        vars = get_atom_vars(atom)
        # print(vars)
        attr = locate_body_var(vars[0],body) # here assume already only compatible attributes are merged
        #print(attr)
        # locate head variables: relation: attributes
        if attr != None:
            # print(attr[0])
            # [print(r) for r in self.schema.relations]
            rel = schema.rel_index(attr[0])
            # print(rel)
            attr_id = rel.attrs[attr[1]].id
            atom = f'{pred}({vars[0]},{vars[1]},{attr_id})'
        else:
            atom = f'{pred}({vars[0]},{vars[1]},I)'
        #print(atom)
        return atom 
                   
def transform_ternary(rule_list,schema:Schema)-> list[str]:
        # rule_list = self.rules + self.constraints
        transformed_list = []
        # iterating rule list
        for r in rule_list:
            r = r.split(trans_utils.IMPLY,1)
            h = r[0]
            b = r[1]
            b = b[:-1]
            # transform to lace spec first, so starts with eqo
            if not utils.is_empty(h) and (h.startswith(trans_utils.EQO_PRED) or h.startswith(trans_utils.ACTIVE_O_PRED)): 
                h = get_ternary_merge(schema,h,b)
            b_literals = trans_utils.get_body_literals(b)
            b_prime = []
            #print(b_literals)
            for b_literal in b_literals:
                b_literal = b_literal.strip()
                if b_literal.startswith(trans_utils.DEFAULT_NEG):
                    b_atom = b_literal.split(' ',1)[1]
                else:
                    b_atom = b_literal
                a_pred = get_atom_pred(b_atom)
                a_pred = a_pred.strip()
                if trans_utils.EQ_PRED == a_pred or trans_utils.EQO_PRED == a_pred:
                    b_atom = get_ternary_merge(schema,b_atom,b)
                if b_literal.startswith(trans_utils.DEFAULT_NEG):
                    b_literal = f'{trans_utils.DEFAULT_NEG} {b_atom}'
                else:
                    b_literal = b_atom
                b_prime.append(b_literal)
            b_prime = ','.join(b_prime)   
            r = f'{h}{trans_utils.IMPLY}{b_prime}.'        
            transformed_list.append(r)
        return transformed_list
    
def transform_labelled(r_list:list[str], opt_option:str)-> list[str]:
    transformed_list = r_list.copy()
    for i,r in enumerate(r_list):
        h,b_literals = trans_utils.get_rule_parts(r)
        new_h = ''
        if not utils.is_empty(h):
            h_vars = trans_utils.get_atom_vars(h)
            #weight = 0
            if h.startswith(trans_utils.EQ_PRED):
                pred = trans_utils.EQO_PRED if trans_utils.get_atom_pred(h).endswith('o') else trans_utils.EQV_PRED
                if opt_option!= None and opt_option != 'minsvio':
                    h_vars.append(str(i+1))
                else:
                    h_vars.append(str(0)) # 0 when counting soft rule violations
                new_h = utils.get_atom(trans_utils.get_atom_pred(h),tuple(h_vars))
                weight = 1
            elif h.startswith(trans_utils.ACTIVE_PRED):
                if opt_option!=None:
                    h_vars.append(str(i+1))
                else:
                     h_vars.append(str(0))
                new_h = utils.get_atom(trans_utils.get_atom_pred(h),tuple(h_vars))
                #print(new_h)
                weight = 1
            # hvs = ','.join(h_vars[:-1])
            if opt_option == 'maxs' and not h.startswith('i('):
                h_vars_str = ','.join(h_vars)
                w_rule = f'w({h_vars_str},{str(weight)}) {trans_utils.IMPLY} {pred}({h_vars_str}).'
                # print('w_rule',r,w_rule)
                transformed_list.append(w_rule)
        if not h.startswith('i('):
            for j,b in enumerate(b_literals.copy()):
                neg = ''
                if b.startswith(trans_utils.DEFAULT_NEG) :
                    # print(b_pred)
                    b = b.replace(trans_utils.DEFAULT_NEG,'').strip()
                    neg = trans_utils.DEFAULT_NEG
                if b.startswith(trans_utils.EQ_PRED):
                    b_pred = trans_utils.get_atom_pred(b)
                    b_vars = trans_utils.get_atom_vars(b)
                    b_vars.append(trans_utils.ANOMY_VAR)
                    b_atom = utils.get_atom(b_pred,tuple(b_vars))
                    bl = b_atom if utils.is_empty(neg) else f'{neg} {b_atom}'
                    b_literals[j] = bl
            transformed_list.remove(r)
            new_r = trans_utils.make_normal_rule(new_h,b_literals)
            transformed_list.append(new_r)
    # print(transformed_list)
    return transformed_list
    
def get_online_sim_rule(r:str,sim_pred_name = trans_utils.SIM_PRED)-> str:
        h, b_literals = trans_utils.get_rule_parts(r)
        pop_list =[]
        for i,bl in enumerate(b_literals.copy()):
            # TODO: for testing reson here assume sim atoms only occur positively, which is not the case as in dblp we do allow negating sim atoms in constraint bodies
            if bl.startswith(sim_pred_name):
                # remake a online sim atom
                sim_vars = trans_utils.get_atom_vars(bl)
                # moving thresholds
                threshold = b_literals[i+1].split('>=')[1].strip() 
                
                ol_sim_atom = utils.get_atom(trans_utils.SIM_FUNC_PRED,tuple(sim_vars[:-1]))
                ol_sim_literal = f'{ol_sim_atom}>={threshold}'

                b_literals.append(ol_sim_literal)
                pop_list.append(i)
                pop_list.append(i+1)

        for i,p in enumerate(pop_list):
            b_literals.pop(p-i)
        return trans_utils.make_normal_rule(h,b_literals)
    
    
def get_ub_guarded(r:str)-> str:
    # get head variables
    h, b_literals = trans_utils.get_rule_parts(r)
    # head_vars = trans_utils.get_atom_vars(h)
    head_vars = trans_utils.extract_arguments(h)
    # print(head_vars)
    # create up_eq atom with the variables
    up_eq_pred = ''
    if h.startswith(trans_utils.EQO_PRED) or h.startswith(trans_utils.ACTIVE_O_PRED):
        up_eq_pred = f'{trans_utils.UP_EQ}o'
    elif h.startswith(trans_utils.EQV_PRED) or h.startswith(trans_utils.ACTIVE_V_PRED):
        up_eq_pred = f'{trans_utils.UP_EQ}v'
    else:
        up_eq_pred = trans_utils.UP_EQ
    up_eq = utils.get_atom(up_eq_pred,tup=head_vars)
    # append in the rule body
    b_literals.append(up_eq)
    return trans_utils.make_normal_rule(h,b_literals)


class ERSpec:
    def __init__(self, spec_dir) -> None:
        self.spec_dir = spec_dir
        spec = trans_utils.get_rule_list(spec_dir)
        self.rules:list[str] = spec[0] 
        self.constraints:list[str] = spec[1] 
        self.annotations:list[tuple[int,str]] = spec[2] # list of tuples [(r_idx, annotation)]
        self.axioms = []
        self.optimisation = []
        self.heuristics = []
        self.show_list = spec[3]
        
    def __copy__(self):
        spec = ERSpec(self.spec_dir)
        spec.rules = self.rules
        spec.constraints = self.constraints
        spec.annotations = self.annotations
        spec.axioms = self.axioms
        spec.show_list = self.show_list
        return spec
    
    def to_list(self, constraints=True,annotation= True, axioms =True, show = True, heur = False, optimise = False) -> list[str]:
        rules = self.rules
        const = self.constraints if constraints else []
        if annotation:
            rules = [[r] for r in rules]
            for anno in self.annotations:
                rules[anno[0]].insert(0,anno[1])
            rules = utils.flatten_list(rules)
        axiom = self.axioms if axioms else []
        shows = self.show_list if show else []
        heuristics = self.heuristics if heur else []
        optimisation = self.optimisation if optimise else []
        return rules + const + axiom + heuristics + optimisation + shows
        

class ERProgram:
    def __init__(self, schema:Schema,ter=False) -> None:
        self.schema = schema
        self.log = logger('ER Program')
        self.spec:ERSpec = ERSpec(schema.spec_dir)
        self.transformer = LaceTransformer(schema) if self.schema.ver == LACE else LacePTransformer(schema)
        # print(self.transformer.__class__)
        self.ter = ter
        self.sim_pairs = get_sim_pairs(self.schema.spec_dir,)
       
       
       
    def get_spec(self,anonym=False,ub_guarded=True,rec=False, heur = False, opt = 'maxsol', labelled = False) -> list[str]:
    #    return 
        lace_spec = self.transformer.transform_lace(self.spec,anonym=anonym)
        #[print(r) for r in lace_spec.rules]
        if self.ter : lace_spec = self.transformer.transform_tenary(lace_spec)
        if rec: lace_spec = self.transformer.transform_rec(lace_spec)
        if labelled: lace_spec = self.transformer.transform_labelled(lace_spec)
        if ub_guarded:
            lace_spec = self.transformer.transform_ub_guarded(lace_spec)
        lace_spec.axioms = self.transformer.generate_axioms(heur=heur, opt=opt,ter=self.ter) if not labelled \
            else self.transformer.generate_labelled_axioms(opt=opt,ter=self.ter)
        lace_spec.show_list = self.transformer.generate_projs(ter=self.ter,rec=labelled)
        optimise = False
        if opt == 'maxsol' or opt == 'maxcard':
            if heur:
                obj_heur = trans_utils.get_heur_statements(is_global=True,is_ter=self.ter, is_labelled=labelled)
                #obj_heur = HEURISTIC_MAXE_S_OBJ_TER if self.ter else HEURISTIC_MAXE_S_OBJ
                val_heur = trans_utils.get_heur_statements(is_global=False,is_ter=self.ter, is_labelled=labelled)
                # lace_spec.heuristics = [obj_heur, HEURISTIC_MAXE_S_VAL]
                lace_spec.heuristics = [obj_heur, val_heur]
            if opt == 'maxcard':
                obj_opt = trans_utils.get_optim_statements(is_global=True,is_ter=self.ter, is_labelled=labelled, is_max=True)
                val_opt = trans_utils.get_optim_statements(is_global=False,is_ter=self.ter, is_labelled=labelled, is_max=True)
                # obj_opt = MAX_CARD_OBJ_TER if self.ter else MAX_CARD_OBJ
                lace_spec.optimisation = [obj_opt, val_opt]
                optimise = True
        elif opt.startswith('minvio'):
            if heur:
                obj_heur = trans_utils.get_heur_statements(is_global=True,is_ter=self.ter, is_labelled=labelled, is_neq=True)
                val_heur = trans_utils.get_heur_statements(is_global=False,is_ter=self.ter, is_labelled=labelled, is_neq=True)
                # obj_heur = HEURISTIC_MINV_OBJ_TER if self.ter else HEURISTIC_MINV_OBJ
                # lace_spec.heuristics = [HEURISTIC_MINV_OBJ, HEURISTIC_MINV_VAL]
                lace_spec.heuristics = [obj_heur, val_heur]
            if opt == 'minvio':
                obj_opt = trans_utils.get_optim_statements(is_global=True,is_ter=self.ter, is_labelled=labelled, is_max=False, is_neq=True)
                val_opt = trans_utils.get_optim_statements(is_global=False,is_ter=self.ter, is_labelled=labelled, is_max=False, is_neq=True)
                #obj_opt = MIN_NEQ_OBJ_TER if self.ter else MIN_NEQ_OBJ
                #lace_spec.optimisation = [MIN_NEQ_OBJ, MIN_NEQ_VAL]
                lace_spec.optimisation = [obj_opt, val_opt]
                optimise = True
        return lace_spec.to_list(heur=heur,optimise=optimise)
    
    def get_max_support_spec(self,anonym=False,ub_guarded=True, heur = False, opt = 'maxs') -> list[str]:
        lace_spec = self.transformer.transform_lace(self.spec,anonym=anonym)
        if self.ter : lace_spec = self.transformer.transform_tenary(lace_spec)
        lace_spec = self.transformer.transform_max_support(lace_spec)
        lace_spec.axioms = self.transformer.generate_labelled_axioms(opt=opt,ter=self.ter)
        lace_spec.show_list = self.transformer.generate_projs(rec=True,ter=self.ter)
        #if heur: lace_spec.heuristics = [HEURISTIC_MAXS_C_OBJ, HEURISTIC_MAXS_C_VAL]
        if heur: 
            obj_heur = trans_utils.get_heur_statements(is_global=True,is_ter=self.ter, is_labelled=True, is_weight=True)
            val_heur = trans_utils.get_heur_statements(is_global=False,is_ter=self.ter, is_labelled=True, is_weight=True)
            lace_spec.heuristics = [obj_heur, val_heur]
        
        obj_opt = trans_utils.get_optim_statements(is_global=True,is_ter=self.ter, is_labelled=True, is_weight=True)
        val_opt = trans_utils.get_optim_statements(is_global=False,is_ter=self.ter, is_labelled=True, is_weight=True)
        lace_spec.optimisation = [obj_opt, val_opt]
        #lace_spec.optimisation = [MAX_SUPPORT_OBJ, MAX_SUPPORT_VAL]
        optimise = opt == 'maxs'
        return lace_spec.to_list(heur=heur,optimise=optimise)
        
    def get_min_soft_vio_spec(self,anonym=False,ub_guarded=True, heur=False, opt = 'maxsol') -> list[str]:
        lace_spec = self.transformer.transform_lace(self.spec,anonym=anonym)
        if self.ter : lace_spec = self.transformer.transform_tenary(lace_spec)
        lace_spec = self.transformer.transform_min_soft_vio(lace_spec)
        lace_spec.axioms = self.transformer.generate_labelled_axioms(opt=opt,ter=self.ter)
        lace_spec.show_list = self.transformer.generate_projs(rec=True,ter=self.ter)
        if heur: 
            obj_heur = trans_utils.get_heur_statements(is_global=True,is_ter=self.ter, is_labelled=True, is_neq=True)
            val_heur = trans_utils.get_heur_statements(is_global=False,is_ter=self.ter, is_labelled=True, is_neq=True)
            lace_spec.heuristics = [obj_heur, val_heur]
        
        obj_opt = trans_utils.get_optim_statements(is_global=True,is_ter=self.ter, is_labelled=True, is_neq=True, is_max=False)
        val_opt = trans_utils.get_optim_statements(is_global=False,is_ter=self.ter, is_labelled=True, is_neq=True, is_max=False)
        #if heur:  lace_spec.heuristics = [HEURISTIC_MINVP_VAL, HEURISTIC_MINVP_OBJ]
        optimise = opt == 'minsvio'
        lace_spec.optimisation = [obj_opt, val_opt]
        # lace_spec.optimisation = [MIN_SOFTVIO_OBJ, MIN_SOFTVIO_VAL]
        return lace_spec.to_list(heur=heur,optimise=optimise)
        # 
    
    def get_sim_programs(self,)->tuple[list[str],list[str]]:
        spec = self.transformer.transform_lace(self.spec)
        #print(spec)
        ub_spec = self.transformer.transform_approx(spec,sol_type=UB)
        prg_p1 = self.transformer.transform_online_sim(ub_spec)
        prg_p2 = self.transformer.transform_sim(ub_spec)
        prg_p1.axioms=self.transformer.generate_axioms(approx=True)
        prg_p1.show_list = self.transformer.generate_projs()
        prg_p2.axioms = self.transformer.generate_axioms(approx=True)
        prg_p1_lst = prg_p1.to_list(constraints=False,annotation=False)
        prg_p2_lst = prg_p2.to_list(constraints=False,annotation=False)
        return prg_p1_lst, prg_p2_lst
    
    def get_UB(self,anonym = False)-> list[str]:
        spec = self.transformer.transform_lace(self.spec, anonym=anonym)
        spec = self.transformer.transform_approx(spec,sol_type=UB)
        return spec.to_list(constraints=False,annotation=False)
     
    def get_LB(self,anonym = False,ub_guarded=False)->list[str]:
        spec = self.transformer.transform_lace(self.spec, anonym=anonym)
        spec = self.transformer.transform_approx(spec,sol_type=LB)
        if ub_guarded: spec = self.transformer.transform_ub_guarded(spec)
        return spec.to_list(constraints=False,annotation=False)
    
    
    def get_atombase(self,multi_lvl=False,cache=False) -> set[str]:
        if multi_lvl:
            name = f'{self.schema.name}-multi' 
        elif self.ter: 
            name = f'{self.schema.name}-ter' 
        elif self.schema.is_trc:
            name = f'{self.schema.name}-trc'
        else:
            name = f'{self.schema.name}'
        if not self.schema.is_trc:
            atoms = utils.get_atoms(source_func = self.__load_atombase,cache_dir= CACHE_DIR,fname = name, multi_lvl = multi_lvl)
        else:
            atoms = utils.get_atoms(source_func = self.__load_trc_atombase,cache_dir= CACHE_DIR,fname = name, multi_lvl = multi_lvl)
        return set(atoms)
    
    def __load_atombase(self,multi_lvl=False) -> set[str]:
        self.log.info("* Starting loading domain and processing atom base ...")
        atom_base = set()
        multi_lvl_token = ',0' if multi_lvl else ''
        escape = 'poke' in self.schema.name
        print('escape', escape)
        #[fixed]: avoid calculating the similarity scores of IDs
        # TODO: [2023-01-23] iterating attr set of the schema instead of instance records?
        for r_name,tbl in self.schema.tbls.items():
            rel = self.schema.rel_index(r_name)
            for _,row in tbl[1].iterrows():
                r_tup = get_default_tup(rel)
                #r_tup = r_tup[1:]
                # [2023-11-23] modified, canel tuple id
                for a_idx,attr_ in enumerate(tbl[1].columns):
                    if self.schema.refs !=None and (r_name,attr_) in self.schema.refs:
                        attr = self.schema.index_attr(self.schema.refs[(r_name,attr_)][1],self.schema.refs[(r_name,attr_)][0])
                    else: 
                        attr = self.schema.index_attr(attr_,r_name)
                    # TODO: remove condition
                    if attr!=None:
                        val = add_dom_val(attr,row[attr_],ter=self.ter,escape=escape)
                        reflect_eq = ''
                        if (attr.type == Attribute.MERGE or attr.type == Attribute.O_MERGE) and val != trans_utils.DF_EMPTY:
                                # reflect_eq = f'{EQ_PRED}({val},{val},0).'
                            if self.ter:
                                reflect_eq = f'{self.transformer.eqo_pred}({val},{val},{attr.id}{multi_lvl_token}).'
                            else:
                                reflect_eq = f'{self.transformer.eqo_pred}({val},{val}{multi_lvl_token}).'
                        # joins of null are not premitted
                        elif attr.type == Attribute.V_MERGE:
                        #and val != trans_utils.DF_EMPTY:
                            lbl = '' if not multi_lvl else ',0'
                            tid = row['tid']
                            v_pos = f'{str(tid)},{str(a_idx)}'
                            reflect_eq = f'{trans_utils.EQV_PRED}({v_pos},{v_pos}{lbl}).'
                            proj_fact = f'{trans_utils.PROJ_PRED}({v_pos},{val}).'
                            atom_base.add(proj_fact)
                        #print(a_idx)
                        atom_base.add(reflect_eq)
                        r_tup[a_idx] = val
                # r_tup = r_tup[1:]
                r_tup_str = ','.join(r_tup)
                r_atom =f'{r_name}({r_tup_str}).'
                atom_base.add(r_atom)
        return atom_base 
    
    def __load_trc_atombase(self,multi_lvl=False) -> set[str]:
        self.log.info("* Starting loading domain and processing atom base ...")
        atom_base = set()
        multi_lvl_token = ',0' if multi_lvl else ''

        #[fixed]: avoid calculating the similarity scores of IDs
        # TODO: [2023-01-23] iterating attr set of the schema instead of instance records?
        for r_name,tbl in self.schema.tbls.items():
            for _,row in tbl[1].iterrows():
                #r_tup = r_tup[1:]
                # [2023-11-23] modified, canel tuple id
                for a_idx,attr_ in enumerate(tbl[1].columns):
                    if self.schema.refs !=None and (r_name,attr_) in self.schema.refs:
                        attr = self.schema.index_attr(self.schema.refs[(r_name,attr_)][1],self.schema.refs[(r_name,attr_)][0])
                    else: 
                        attr = self.schema.index_attr(attr_,r_name)
                    # TODO: remove condition
                    if attr!=None:
                        val = add_dom_val(attr,row[attr_],ter=self.ter,escape=escape)
                        reflect_eq = ''
                        tid = row['tid']
                        v_pos = f'{str(tid)},{str(attr_)}'
                        if (attr.type == Attribute.MERGE or attr.type == Attribute.O_MERGE) and val != trans_utils.DF_EMPTY:
                            # print('-----')
                                # reflect_eq = f'{EQ_PRED}({val},{val},0).'
                            if self.ter:
                                reflect_eq = f'{self.transformer.eqo_pred}({val},{val},{attr.id}{multi_lvl_token}).'
                            else:
                                reflect_eq = f'{self.transformer.eqo_pred}({val},{val}{multi_lvl_token}).'
                        # joins of null are not premitted
                        elif attr.type == Attribute.V_MERGE:
                        #and val != trans_utils.DF_EMPTY:
                            reflect_eq = f'{trans_utils.EQV_PRED}({v_pos},{v_pos}).'
                        proj_fact = f'att({v_pos},{val}).'
                        atom_base.add(proj_fact)
                        atom_base.add(reflect_eq)
                r_atom =f'{r_name}({str(tid)}).'
                atom_base.add(r_atom)
        return atom_base 
    
class Transformer:
    def __init__(self,schema:Schema) -> None:
        self.schema = schema
        self.eqo_pred = ''
        self.activeo_pred = ''
    
    @abstractmethod 
    def transform_lace(self,er_spec:ERSpec,anonym=False) -> ERSpec:
        pass
    @abstractmethod 
    def transform_approx(self,er_spec:ERSpec,sol_type = UB) ->ERSpec:
        pass
    @abstractmethod 
    def transform_datalog(self,er_spec:ERSpec) -> ERSpec:
        pass
    @abstractmethod 
    def transform_tenary(self,er_spec:ERSpec) -> ERSpec:
        pass
    @abstractmethod 
    def transform_online_sim(self,er_spec:ERSpec) -> ERSpec:
        pass
    @abstractmethod 
    def transform_sim(self,er_spec:ERSpec) -> ERSpec:
        pass
    @abstractmethod 
    def transform_ub_guarded(self,er_spec:ERSpec) -> ERSpec:
        pass
    @abstractmethod 
    def transform_rec(self,er_spec:ERSpec) -> ERSpec:
        pass
    @abstractmethod 
    def generate_axioms(self,rec=False,ter=False,approx=False) -> list[str]:
        pass
    
class LaceTransformer(Transformer):
    UB = 0
    LB = 1
    def __init__(self,schema:Schema) -> None:
        super().__init__(schema)
        self.eqo_pred = trans_utils.EQ_PRED if self.schema.ver == LACE else trans_utils.EQO_PRED
        self.activeo_pred = trans_utils.ACTIVE_PRED if self.schema.ver == LACE else trans_utils.ACTIVE_O_PRED
    
    def __transform_rules(self,er_spec:ERSpec,anonym=False) -> tuple[list[str],list[str]]:
        rules = er_spec.rules
        transformed_rules = []
        transformed_constraints = []
        # iterate rule head, collecting the two sets of attributes participating eqo and eqv respectively
        for r in rules:
            r = r.split(trans_utils.IMPLY,1)
            h = r[0]
            # get rule bodies
            b = r[1]
            b = b[:-1]
            b_literals = trans_utils.get_body_literals(b)
            b_literals_cp = b_literals.copy()
            # find joins in the rule bodies
            body_joins_dict = trans_utils.get_body_joins(b_literals)
            for var, count in body_joins_dict.items():
                var_attr_pos = trans_utils.locate_body_var(var,b)
                #print(var_attr_pos)
                rel = self.schema.rel_index(var_attr_pos[0])
                #print(len(rel.attrs))
                var_attr = rel.attrs[var_attr_pos[1]]
                # new a fresh variable starting from the second occurance,
                fresh_vars = [f'{var}{str(i+1)}' for i in range(count)]
                fresh_vars[0] = var # keep a copy as the same variable as before, in case the variable occurs in inequality atoms
                fresh_vars_index = 0  
                # replace the var with fresh vars
                for i,bl in enumerate(b_literals_cp):
                    if re.match(trans_utils.REL_PAT,bl):
                        b_pred = get_atom_pred(bl)
                        b_atom_vars = trans_utils.get_atom_vars(b_literals[i])
                        if var in b_atom_vars:
                            # print(len(fresh_vars),fresh_vars_index)
                            b_atom_vars[b_atom_vars.index(var)] = f'{fresh_vars[fresh_vars_index]}'
                            fresh_vars_index+=1
                            new_bl = utils.get_atom(pred_name=b_pred,tup=tuple(b_atom_vars))
                            # print(i,new_bl)
                            b_literals[i] = new_bl
                # if it is a join on eqo merge variables
                if var_attr.type == Attribute.MERGE or Attribute.O_MERGE:
                    # otherwise, new another copy as common variable VC, then for each of the variables newed previously, append eq(X',XC) to the rule body.
                    if count>2:
                        common_var = f'{var}{str(count+1)}'
                        for fv in fresh_vars:
                            eqo = f'{trans_utils.EQ_PRED}({fv},{common_var})'
                            b_literals.append(eqo)
                    # if no more than 2, append directly a eqo(X,X'), 
                    elif count == 2:
                        eqo = f'{trans_utils.EQ_PRED}({fresh_vars[0]},{fresh_vars[1]})'
                        b_literals.append(eqo)

            if anonym:
                if utils.is_empty(h):
                    distinguished_vars = trans_utils.get_distinguished_vars(b_literals)
                else:
                    distinguished_vars = trans_utils.get_distinguished_vars([h]+b_literals)

                new_body_lit_cp = b_literals.copy()
                for i,bl in enumerate(new_body_lit_cp):
                    if bl.startswith(trans_utils.DEFAULT_NEG) :
                        # print(b_pred)
                        bl = bl.replace(trans_utils.DEFAULT_NEG,'').strip()
                    b_pred = trans_utils.get_atom_pred(bl)
                    
                    if not utils.is_empty(b_pred):
                        b_vars = trans_utils.get_atom_vars(bl)
                        for j,bv in enumerate(b_vars.copy()):
                            if bv in distinguished_vars:
                                b_vars[j] = trans_utils.ANOMY_VAR
                        anonmyed_bl = utils.get_atom(b_pred,tuple(b_vars))
                        if b_literals[i].startswith(trans_utils.DEFAULT_NEG): anonmyed_bl= f'{trans_utils.DEFAULT_NEG} {anonmyed_bl}'
                        b_literals[i] = anonmyed_bl
                            
            new_b = ','.join(b_literals)
            new_r = f'{h}{trans_utils.IMPLY}{new_b}{trans_utils.DOT}'
            if utils.is_empty(h):
                transformed_rules.append(new_r)
            else:
                transformed_constraints.append(new_r)
            return transformed_rules, transformed_constraints
    
    
    def generate_projs(self,ter=False,rec=False) -> list[str]:
        merge_attrs:list[Attribute] = [a for a in self.schema.attrs if a.type == Attribute.MERGE or a.type == Attribute.O_MERGE]
        show_list:list[str] = [] 
        iter_var = ',R' if rec else ''
        eq_pred_rec = trans_utils.EQO_PRED
        #f'{self.eqo_pred}' if rec else self.eqo_pred # [TODO] add a condition, assigning predicate meq if actual rec 
        if self.schema.type == Schema.MULTREL:
            for a in merge_attrs:
                v_idx = 0
                pred_name = a.rel_name
                rel = self.schema.rel_index(pred_name)
                merge_idx = rel.attr_index(a.id)
                tup_1 = get_default_tup(rel)
                for i in range(len(tup_1)):
                    tup_1[i] = f'V{v_idx}'
                    v_idx+=1
                tup_2 = get_default_tup(rel)
                for i in range(len(tup_2)):    
                    tup_2[i] = f'V{v_idx}'
                    v_idx+=1
                merge_var_X = tup_1[merge_idx]
                merge_var_Y = tup_2[merge_idx]
                tup_1_str = ','.join(tup_1)
                tup_2_str = ','.join(tup_2)
                uaid = '' if not ter else f',{a.id}'
                if rec:
                    show_directive = f'{trans_utils.SHOW}({pred_name},{merge_var_X},{merge_var_Y}):{pred_name}({tup_1_str}),{pred_name}({tup_2_str}),{eq_pred_rec}({merge_var_X},{merge_var_Y}{uaid},R),{merge_var_X}!={merge_var_Y}{trans_utils.DOT}'
                else:
                    show_directive = f'{trans_utils.SHOW}({pred_name},{merge_var_X},{merge_var_Y}):{pred_name}({tup_1_str}),{pred_name}({tup_2_str}),{trans_utils.EQ_PRED}({merge_var_X},{merge_var_Y}{uaid}),{merge_var_X}!={merge_var_Y}{trans_utils.DOT}'
                #show =  '#show(release,X,Y): release(X,RGI,AC,NA,B,S,PA,LA,SC,Q),release(Y,RGI1,AC1,NA1,B1,S1,PA1,LA1,SC1,Q1),eq(X,Y,28),not eq(RGI,RGI1,24).'
                #show_list.append(show)
                show_list.append(show_directive)
                
        else:
            # check self relation numbers
            is_pair = len(self.schema.relations) > 1
            # if greater than 1 e.g. dblp
            srels = list(self.schema.relations)
            rel1 = srels[0]
            rel2 = srels[1] if is_pair else srels[0]
            pred_name1 = rel1.name
            pred_name2 = rel2.name
            tup_1 = get_default_tup(rel1)
            v_idx = 0
            for i in range(len(tup_1)):
                tup_1[i] = f'V{v_idx}'
                v_idx+=1
            tup_2 = get_default_tup(rel2)
            for i in range(len(tup_2)):    
                tup_2[i] = f'V{v_idx}'
                v_idx+=1
            a = merge_attrs[0]
            merge_idx = rel1.attr_index(a.id)
            merge_var_X = tup_1[merge_idx]
            merge_var_Y = tup_2[merge_idx]
            tup_1_str = ','.join(tup_1)
            tup_2_str = ','.join(tup_2)
            uaid = '' if not ter else f',{a.id}'
            if rec:
                show_directive = f'{trans_utils.SHOW}({merge_var_X},{merge_var_Y}{iter_var}):{pred_name1}({tup_1_str}),{pred_name2}({tup_2_str}),{eq_pred_rec}({merge_var_X},{merge_var_Y}{uaid},R),{merge_var_X}!={merge_var_Y}{trans_utils.DOT}'
            else:
                show_directive = f'{trans_utils.SHOW}({merge_var_X},{merge_var_Y}):{pred_name1}({tup_1_str}),{pred_name2}({tup_2_str}),{self.eqo_pred}({merge_var_X},{merge_var_Y}{uaid}),{merge_var_X}!={merge_var_Y}{trans_utils.DOT}'
            
            show_list.append(show_directive)
        show_list.insert(0,'#show.')
        return show_list
        # return process_projs(self.schema,ter=ter,rec=rec)
    
    def generate_annotation(self,er_spec:ERSpec,ter = False) -> list[tuple[int, str]]:
        annotations = list()
        for i, r in enumerate(er_spec.rules):
            annotations.append((i,get_trace_rule_desc(self.schema,r,ter=ter)))
        return annotations
    
    
    def generate_axioms(self,rec=False,ter=False, approx=False) -> list[str]:
        trace_trans_ter = f'{trans_utils.ANTD_TRACE_RULE}{{"(%,%) {trans_utils.TRANS_DESC} (%,%) - (%,%)", X,Z,X,Y,Z,Y}}.'
        
        eq_axioms_ter_rec = [f'{self.eqo_pred}(X,Y,R,i) {trans_utils.IMPLY} {self.eqo_pred}(X,Z,R,i), {self.eqo_pred}(Z,Y,R,I), I<i.', f'{self.eqo_pred}(X,Y,R,I) {trans_utils.IMPLY} {self.eqo_pred}(Y,X,R,I).']
        eq_axioms_rec = [f'{self.eqo_pred}(X,Y,i) {trans_utils.IMPLY} {self.eqo_pred}(X,Z,i), {self.eqo_pred}(Z,Y,I), I<i.', f'{self.eqo_pred}(X,Y,I) {trans_utils.IMPLY} {self.eqo_pred}(Y,X,I).']
        eq_axioms_ter = [trace_trans_ter, f'{self.eqo_pred}(X,Y,R) {trans_utils.IMPLY} {self.eqo_pred}(X,Z,R), {self.eqo_pred}(Z,Y,R).', f'{self.eqo_pred}(X,Y,R) {trans_utils.IMPLY} {self.eqo_pred}(Y,X,R).']
        eq_axioms = [trace_trans_ter, f'{self.eqo_pred}(X,Y) {trans_utils.IMPLY} {self.eqo_pred}(X,Z), {self.eqo_pred}(Z,Y).', f'{self.eqo_pred}(X,Y) {trans_utils.IMPLY} {self.eqo_pred}(Y,X).']

        activeo_choice_ter = f'{{{self.eqo_pred}(X,Y,R)}} {trans_utils.IMPLY} {self.activeo_pred}(X,Y,R).'
        activeo_choice = f'{{{self.eqo_pred}(X,Y)}} {trans_utils.IMPLY} {self.activeo_pred}(X,Y).'
        
        if ter and rec:
            return eq_axioms_ter_rec+ [trans_utils.EMPTY_TGRS]
        elif ter:
            axioms = eq_axioms_ter + [trans_utils.EMPTY_TGRS,trans_utils.TRACE_EQ_TER]
            if not approx:
                axioms.append(activeo_choice_ter)
            return axioms
        elif rec:
            return eq_axioms_rec+ [trans_utils.EMPTY_TGRS]
        else:
            axioms = eq_axioms + [trans_utils.EMPTY_TGRS,trans_utils.TRACE_EQ_TER]
            if not approx:
                axioms.append(activeo_choice)
            return axioms
        

    
    def transform_lace(self,er_spec:ERSpec,anonym=False) -> ERSpec:
        er_spec = copy.copy(er_spec)
        # print(er_spec)
        transformed = self.__transform_rules(er_spec,anonym)
        er_spec.rules = transformed[0]
        er_spec.constraints = transformed[1]
        return er_spec
    
    def transform_approx(self,er_spec:ERSpec,sol_type)->ERSpec:
        er_spec = copy.copy(er_spec)
        rules = er_spec.rules if sol_type == UB else [r for r in er_spec.rules if r.startswith(trans_utils.EQ_PRED)]
        # dir = self.spec_dir
        transformed_rules = list()
        for r in rules:  
            if not r.startswith('%'):      
                r = r.split(trans_utils.IMPLY,1)
                h = r[0]
                b = r[1]
                if h.startswith(trans_utils.ACTIVE_PRED):
                    h = h.replace(trans_utils.ACTIVE_PRED,trans_utils.EQ_PRED)
                    transformed_rules.append(f'{h}{trans_utils.IMPLY}{b}')
                elif h.startswith(trans_utils.EQ_PRED):
                    transformed_rules.append(f'{h}{trans_utils.IMPLY}{b}')
            else:
                transformed_rules.append(r)
        er_spec.rules = transformed_rules
        er_spec.constraints = []
        er_spec.annotations = er_spec.annotations[:len(rules)]
        return er_spec
        
    def transform_datalog(self,er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        transformed_list = []
        def add_uq(atom:str)->str:
            is_relational = re.match(trans_utils.REL_PAT,atom)
            if is_relational:
                vars = trans_utils.get_atom_vars(atom)
                pred = trans_utils.get_atom_pred(atom)
            else:
                vars = re.split(DEF_OPERA_PAT, atom)                

            for j,v in enumerate(vars.copy()):
                if v[0].isupper():
                    vars[j] = f'?{v}'
            return utils.get_atom(pred,vars) if is_relational else f'{vars[0]}{vars[1]}{vars[2]}'
        
        # take input lb or ub
        for r in er_spec.rules:
            r = r.split(trans_utils.IMPLY,1)
            if len(r) <2:
                transformed_list.append(r[0])
                continue
            h = r[0].strip()
            b = r[1].strip()
            h = add_uq(h)
            b = b[:-1].strip()
            b_literals = trans_utils.get_body_literals(b)
            
            pop_list = []
        # for each rule, for each variable, and universal quantifier
            for i,bl in enumerate(b_literals.copy()):
                if not bl.startswith(trans_utils.DEFAULT_NEG):
                    if trans_utils.NOT_EQUAL in bl:
                        pop_list.append(i)
                    else:
                        b_literals[i] = add_uq(bl.strip())  
                else:
                    bl = bl.replace(trans_utils.DEFAULT_NEG,'',1).strip()
                    b_literals[i] = f'~{add_uq(bl)}'
            for i,p in enumerate(pop_list):
                b_literals.pop(p-i)
            new_b = ','.join(b_literals)
            new_r = f'{h}{trans_utils.IMPLY}{new_b}{trans_utils.DOT}'
            transformed_list.append(new_r)
        er_spec.rules = transformed_list
        return er_spec
    
    def transform_tenary(self,er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        er_spec.rules = transform_ternary(er_spec.rules,self.schema)
        er_spec.constraints = transform_ternary(er_spec.constraints,self.schema)
        return er_spec
    
    def transform_online_sim(self,er_spec:ERSpec)-> ERSpec:
        er_spec = copy.copy(er_spec)
        er_spec.rules = [get_online_sim_rule(r) for r in er_spec.rules]
        return er_spec
    
    def transform_sim(self, er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        rule_list = er_spec.rules
        commas = re.compile(r"(,)\1+", re.IGNORECASE)
        to_be_sim_rules = set()
        for i, r in enumerate(rule_list):        
            # 1) find sim atoms and map sim atoms to rules
            atoms = trans_utils.ATOM_PAT.findall(r)
            sims = [a for a in atoms if a.startswith(trans_utils.SIM_PRED)]
            if len(sims)>0:
                for s in sims:
                    svs = get_atom_vars(s)
                    if not trans_utils.SIM_JOIN_PAT.match(s):
                        # Start step 2 of new sim algorithm [2023-11-18]
                        # to syntheise to be sim rules for step 2 here
                        # 1) remove all the sim literals in rule body
                        r_prime = re.sub(trans_utils.SIM_THRESH_PAT,'',r)
                        r_prime = re.sub(commas,',',r_prime)
                        # 2) move rule head eq to rule body
                        r_prime = r_prime.split(trans_utils.IMPLY)
                        r_prime_h = r_prime[0]
                        r_prime_bs = r_prime[1][:-1]
                        if r_prime_bs.endswith(','):
                            r_prime_bs = f'{r_prime_bs}{r_prime_h}.'
                        else:
                            r_prime_bs = f'{r_prime_bs},{r_prime_h}.'
                        # 3) add sim of the iteration to rule head
                        s_tup = trans_utils.VAR_PAT.findall(s)[0].split(',')[:-1]
                        r_prime_h = f'{trans_utils.SIM_PRED}({s_tup[0]},{s_tup[1]})'
                        r_prime = f'{r_prime_h}{trans_utils.IMPLY}{r_prime_bs}'
                        # 4) store in the set 
                        to_be_sim_rules.add(r_prime)
                        # End step 2 of new sim algorithm [2023-11-18]
        # update step 2 of new sim algorithm [2023-11-18]
        to_be_sim_rules.add(f'{trans_utils.TO_SIM}(X,Y) {trans_utils.IMPLY} {trans_utils.SIM_PRED}(X,Y), not {trans_utils.SIM_PRED}(X,Y,_), not {trans_utils.SIM_PRED}(Y,X,_).')
        to_be_sim_rules = list(to_be_sim_rules)
        er_spec.rules = to_be_sim_rules
        return er_spec
    
    def transform_ub_guarded(self,er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        rules = er_spec.rules
        print(rules)
        to_be_trans =  [r for r in rules if not r.strip().startswith('i(')]
        er_spec.rules = [get_ub_guarded(r) for r in to_be_trans] + [r for r in rules if r.strip().startswith('i(')]
        return er_spec
    
    def transform_rec(self,er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        rules = er_spec.rules
        # atom_base = self.get_atombase(ter=ter)
        # get base program
        # iterate rules
        transformed_rules = []
        # for each r in Pi
        iter_var = 'ITER'
        for r in rules:
            r = r.split(f'{trans_utils.IMPLY}',1)
            #print(r)
            r_head = r[0]
            #print(r_head)
            r_h_pred, r_h_tup = utils.get_atom_tup(r_head)
            # change rule head from eq(x,y) to eq(x,y,i)
            r_h_tup = list(r_h_tup)
            r_h_tup.append('i')
            r_head = utils.get_atom_(r_h_pred,r_h_tup)[:-1]
            bodies = trans_utils.get_body_literals(r[1]) 
            #print(bodies)
            for i,b in enumerate(bodies[:]):
                # print(bodies[i])
                if b.startswith(self.eqo_pred): # no negative eq in rule bod
                    b_pred, b_tup = utils.get_atom_tup(b)
                    curr_iter_var = f'{iter_var}{str(i)}'
                    b_tup = list(b_tup)
                    b_tup.append(f'{iter_var}{str(i)}')
                    # bodies[i] = utils.get_atom_(b_pred,)
                    cond = f'{curr_iter_var}{trans_utils.LESS}i' 
                    # for each eq in rule bodies
                    # replace eq with eq(x,y,it_idx), it_idx != i,
                    #print(bodies[i])
                    bodies[i] = utils.get_atom_(b_pred,b_tup)[:-1] + ',' + cond
            if max:
                # trans_utils.get
                r_h_tup_b = r_h_tup[:-1]
                # r_h_tup_b.append(f'{ANOMY_VAR}')
                r_h_tup_b_str = ','.join(r_h_tup_b)
                bodies.append(f'{self.eqo_pred}({r_h_tup_b_str})')
                #print(bodies)
            bodies = ','.join(bodies)
            rule = f'{r_head} {trans_utils.IMPLY} {bodies}' 
            rule = rule if rule.endswith(trans_utils.DOT) else f'{r_head} {trans_utils.IMPLY} {bodies}{trans_utils.DOT}' 
            transformed_rules.append(rule)
            
        #rec_eq_axioms = _EQ_AXIOMS_REC_TER if ter else _EQ_AXIOMS_REC
        # transformed_rules.append(rec_eq_axioms)
        #if max:
         #   maxsol_rec = MEQ_REC_TER if ter else MEQ_REC
          #  transformed_rules.append(maxsol_rec)
        #transformed_rules.insert(0,f'{trans_utils.PROGRAM} spec(i).')
        #[print(r) for r in transformed_rules]
        #return base + transformed_rules
        
class LacePTransformer(LaceTransformer): 
    UB = 0
    LB = 1
    
    def __init__(self, schema: Schema) -> None:
        super().__init__(schema)
        self.eqo_pred = trans_utils.EQO_PRED
        self.activeo_pred = trans_utils.ACTIVE_O_PRED

    def transform_lace(self,er_spec:ERSpec,anonym=False) -> ERSpec:
        er_spec = copy.copy(er_spec)
        transformed_list:list[str] = []
        rule_list = er_spec.rules+er_spec.constraints
        
        # store null pos as a list of dict (one null pos may correspond to multiple conditions)
        # null_pos_list = []
        # for c in er_spec.constraints:
        #     rel = is_check_constraint(c,self.schema)
        #     if not utils.is_empty(rel):
        #         null_pos = get_null_positions(c,self.schema)
        #         null_pos_list.append(null_pos)
        
        print('is annoym transformlace', anonym)
        # iterate rule head, collecting the two sets of attributes participating eqo and eqv respectively
        for r in rule_list:
            new_r,intersect_list = transform_lacep_rule(r,self.schema,self.eqo_pred,anonym)
            transformed_list+= intersect_list
            transformed_list.append(new_r)
        #print(transformed_list)
        #print(intersect_list)
        er_spec.rules = [r for r in transformed_list if not r.strip().startswith(trans_utils.IMPLY)]
        # r11 ="i(T1,4,T2,4) :- val(T1,4,PRJX2),val(T2,4,PRJX2),not empty(PRJX2),artist(T1,_,_,_,_,_,_,_,_,_,_,_,_,_,_),artist(T2,_,_,_,_,_,_,_,_,_,_,_,_,_,_)."
        # er_spec.rules.append(r11)
        # r11 = 'i(TU1,2,TU2,2) :- val(TU1,2,PRJX2),val(TU2,2,PRJX2),not empty(PRJX2),cora(TU1,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_),cora(TU2,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_).'
        # er_spec.rules.append(r11)
        # r11 = 'i(TU1,2,TU2,2) :-val(TU1,2,PRJX2),val(TU2,2,PRJX2),not empty(PRJX2),pokemon(TU1,V9,V10,V11,V12,V13,V14,V15),pokemon(TU2,_,_,_,_,_,_,_).'
        # er_spec.rules.append(r11)
        #rdebug = ':- not eqv(25296,6,29692,6).'
        # er_spec.rules.append(r11)
        #er_spec.rules.append(r12)
        
        er_spec.constraints = [i for i in transformed_list if i.strip().startswith(trans_utils.IMPLY)]
        #print(er_spec.rules)
        return er_spec  
    
    def transform_tenary(self,er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        #global_rules = [r for r in er_spec.rules if r.startswith(trans_utils.EQO_PRED) or r.startswith(trans_utils.ACTIVE_O_PRED)]
        #local_rules = [r for r in er_spec.rules if r.startswith(trans_utils.EQV_PRED) or r.startswith(trans_utils.ACTIVE_V_PRED)]
        ter_rules= transform_ternary(er_spec.rules,self.schema)
        er_spec.rules = ter_rules
        er_spec.constraints = transform_ternary(er_spec.constraints,self.schema)
        return er_spec
    
    def transform_max_support(self,er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        er_spec.rules = transform_labelled(er_spec.rules,'maxs')
        er_spec.constraints = transform_labelled(er_spec.constraints,'maxs')
        return er_spec
    
    def transform_min_soft_vio(self,er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        er_spec.rules = transform_labelled(er_spec.rules,'minsvio')
        er_spec.constraints = transform_labelled(er_spec.constraints, 'minsvio')
        return er_spec
    
    def transform_labelled(self,er_spec:ERSpec) -> ERSpec:
        er_spec = copy.copy(er_spec)
        er_spec.rules = transform_labelled(er_spec.rules,opt_option=None)
        er_spec.constraints = transform_labelled(er_spec.constraints, None)
        return er_spec
        
    def transform_ub_guarded(self, er_spec: ERSpec) -> ERSpec:
        # print("-------------------- called")
        return super().transform_ub_guarded(er_spec)
    
    def generate_axioms(self,rec=False,ter=False,approx=False, opt = None, heur = False) -> list[str]:
        axioms = super().generate_axioms(rec=rec,ter=ter,approx=approx)
        axioms.insert(0,trans_utils.EQUIV_CELL_SET)
        activeo_choice = f'{{{self.eqo_pred}(X,Y)}} {trans_utils.IMPLY} {self.activeo_pred}(X,Y).'
        if not approx:
            axioms.insert(0,trans_utils.ACTIVE_EQV)
        if heur:
            if opt == 'minvios' or opt == 'minvio':
                axioms.remove(activeo_choice)
                axioms.remove(trans_utils.ACTIVE_EQV)
                axioms.insert(0, ACTIVE_CHOICE_MINV_OBJ)
                axioms.insert(0, ACTIVE_CHOICE_MINV_VAL)
            elif opt == 'minsvio' or opt == 'minsvios':
                axioms.remove(activeo_choice)
                axioms.remove(trans_utils.ACTIVE_EQV)
                axioms.insert(0, ACTIVE_CHOICE_MINSV_OBJ)
                axioms.insert(0, ACTIVE_CHOICE_MINSV_VAL)
        axioms.insert(0,trans_utils.EQV_SYMMETRY)
        axioms.insert(0,trans_utils.EQV_TRANSITIVITY)
        return axioms
    
    def generate_labelled_axioms(self,opt:str,ter:bool=False) -> list[str]:

        #trace_trans = f'{trans_utils.ANTD_TRACE_RULE}{{"(%,%) {trans_utils.TRANS_DESC} (%,%) - (%,%)", X,Z,X,Y,Z,Y}}.'
        eqo_axioms = [ f'{self.eqo_pred}(X,Y,0) {trans_utils.IMPLY} {self.eqo_pred}(X,Z,_), {self.eqo_pred}(Z,Y,_).', f'{self.eqo_pred}(X,Y,0) {trans_utils.IMPLY} {self.eqo_pred}(Y,X,_).']
        eqv_axioms = [ f'{self.eqo_pred}(X,T1,Y,T2,0) {trans_utils.IMPLY} {self.eqo_pred}(X,T1,Z,T3,_), {self.eqo_pred}(Z,T3,Y,T2,_).', f'{self.eqo_pred}(X,T1,Y,T2,0) {trans_utils.IMPLY} {self.eqo_pred}(Y,T2,X,T1,_).']
        if ter:
            eqo_axioms = [ f'{self.eqo_pred}(X,Y,R,0) {trans_utils.IMPLY} {self.eqo_pred}(X,Z,R,_), {self.eqo_pred}(Z,Y,R,_).', f'{self.eqo_pred}(X,Y,R,0) {trans_utils.IMPLY} {self.eqo_pred}(Y,X,R,_).']
            eqv_axioms = [ f'{trans_utils.EQV_PRED}(X,T1,Y,T2,0) {trans_utils.IMPLY} {trans_utils.EQV_PRED}(X,T1,Z,T3,_), {trans_utils.EQV_PRED}(Z,T3,Y,T2,_).', f'{trans_utils.EQV_PRED}(X,T1,Y,T2,0) {trans_utils.IMPLY} {trans_utils.EQV_PRED}(Y,T2,X,T1,_).']
        
        if opt == 'minsvios' or opt == 'minsvio' or opt == 'minvios' or opt == 'minvio':
            active_choice_obj = ACTIVE_CHOICE_MINSV_OBJ if not ter else ACTIVE_CHOICE_MINSV_OBJ_TER
            active_choice = [active_choice_obj, ACTIVE_CHOICE_MINSV_VAL]
        #else opt == 'maxs' or opt == 'maxss':
        else:
            active_choice_obj = ACTIVE_CHOICE_MAXS_OBJ if not ter else ACTIVE_CHOICE_MAXS_OBJ_TER
            active_choice = [active_choice_obj, ACTIVE_CHOICE_MAXS_VAL]
        # else:
        #     active_choice = [ACTIVE_CHOICE_OBJ, ACTIVE_CHOICE_VAL]
        # active_choice = [ACTIVE_CHOICE_MINSV_OBJ, ACTIVE_CHOICE_MINSV_VAL] if 'minsvio' in opt else [ACTIVE_CHOICE_MAXS_OBJ, ACTIVE_CHOICE_MAXS_VAL]
        cell_set = EQUIV_LBL_CELL_SET if not ter else EQUIV_LBL_CELL_SET_TER
        return eqo_axioms + eqv_axioms + active_choice + [trans_utils.EMPTY_TGRS, cell_set]
        
    
    def generate_projs(self, ter=False, rec=False) -> list[str]:
        show_list =  super().generate_projs(ter, rec)
        #print(show_list)
        show_list = [s.replace(f'{trans_utils.EQ_PRED}(',f'{self.eqo_pred}(') for s in show_list]
        # iterates rule list
        merge_v_pairs = trans_utils.get_merge_local_pairs(self.schema.spec_dir)
        # print(merge_v_pairs)
        for pos in merge_v_pairs:
            rel1 = self.schema.rel_index(pos[0][0])
            rel2 = self.schema.rel_index(pos[1][0])
            
            rel1_tup = get_default_tup(rel1)
            rel2_tup = get_default_tup(rel2)
            
            for i in range(len(rel1_tup)):
                rel1_tup[i] = f'V{str(i)}'
            
            for i in range(len(rel1_tup),len(rel1_tup)+len(rel2_tup)):
                rel2_tup[i-len(rel1_tup)] = f'V{str(i)}'
                
            eqv_tup = [rel1_tup[0],str(pos[0][1]),rel2_tup[0],str(pos[1][1])]
            literal = f'{rel1_tup[0]} {trans_utils.NOT_EQUAL} {rel2_tup[0]}'
            eqv = utils.get_atom(trans_utils.EQV_PRED,eqv_tup)
            rel1_atom = utils.get_atom(rel1.name,rel1_tup)
            rel2_atom = utils.get_atom(rel2.name,rel2_tup)
            gt1 = f'{rel1.name},{rel1.attrs[pos[0][1]].name},{rel1_tup[0]},{str(pos[0][1])}'
            gt2 = f'{rel2.name},{rel2.attrs[pos[1][1]].name},{rel2_tup[0]},{str(pos[1][1])}'
            show_directive = f'{trans_utils.SHOW}({gt1},{gt2}): {rel1_atom}, {rel2_atom}, {eqv}, {literal} {trans_utils.DOT}'
            show_list.append(show_directive)
        # debug_show = """
        #     #show.
        #     #show(title_basics,X,X2): title_akas(TU3,X,O,T1,RE,IO),title_akas(TU4,X2,O,T2,RE,IO),T1!=T2,eqo(X,X2,11,_).
        #  """
        # # debug_show = """
        # #     #show.
        # #     #show(cora,X,X2): cora(TU1,_,_,_,_,_,X,_,_,_,_,_,_,_,_,_,_,_),cora(TU2,_,_,_,_,_,X2,_,_,_,_,_,_,_,_,_,_,_),eqo(X,X2),not i(TU1,2,TU2,2),val(TU1,2,PRJX2),val(TU2,2,PRJY2),not empty(PRJX2),not empty(PRJY2),TU1 != TU2.
        # #  """
        # debug_show = """
        #     #show.
        #     #show(pokemon,X,X2): pokemon(TU1,X,N1,SPE1,HE1,WE1,BE1,IDF1),pokemon(TU2,X2,N2,SPE2,HE2,WE2,BE2,IDF2),eqo(X,X2,1,_),not i(TU1,2,TU2,2),val(TU1,2,PRJX2),val(TU2,2,PRJY2),not empty(PRJX2),not empty(PRJY2),TU1 != TU2.
        #  """
        # show_list = [debug_show]
        return show_list
    
if __name__ == "__main__":
    base_dir = './mallegan-results'
    path = './dataset/music/m10+2'
    music_path = [f'{base_dir}/music/{a}-{a}-match.csv' for a in ['area','artist','artist_credit','label','medium','place','recording','release','release_group','track']]
    music_corr_path = [f'{base_dir}/music-corr/{a}-{a}-match.csv' for a in ['area','artist','artist_credit','label','medium','place','recording','release','release_group','track']]
    pokemon_path = [f'{base_dir}/pokemon/{a}-{a}-match.csv' for a in ['ability','item','move','pokemon','species']]
    imdb_path = [f'{base_dir}/imdb/{a}-{a}-match.csv' for a in ['title_basics','name_basics']]
    dblp_path = [f'{base_dir}/dblp-acm-match.csv']
    cora_path = [f'{base_dir}/cora-cora-match.csv']
    music = get_schema('music','./experiment/5-uni/music/music.lp',split='m10+4',data_dir='./dataset/music')
    dblp = get_schema('dblp',spec_dir='./experiment/5-uni/dblp/dblp.lp')
    cora = get_schema('cora',spec_dir='./experiment/5-uni/cora/cora.lp')
    imdb = get_schema('imdb',spec_dir='./experiment/5-uni/imdb/imdb.lp',is_trc=True,ver=LACE_P)
    er_prg = ERProgram(schema=imdb[0],ter = False)
    er_prg.get_atombase()
            
        