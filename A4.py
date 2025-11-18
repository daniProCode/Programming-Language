import ply.lex as lex
import ply.yacc as yacc
import json
import os
import hashlib
import time

# BLOCKCHAIN CLASS DEFINITION
class Block:
    def __init__(self, index, data, previous_hash='', proof=0):
        self.index = index
        self.timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        self.data = data
        self.proof = proof
        self.previous_hash = previous_hash

        self.hash = self.get_hash()

    def get_hash(self):
        block_string = f"{self.index}{self.timestamp}{json.dumps(self.data)}{self.previous_hash}{self.proof}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.genesis_block()]
        self.difficulty = 4

    def genesis_block(self):
        return Block(0, {"Genesis": "Block"}, "0")

    def get_last_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        new_block.previous_hash = self.get_last_block().hash
        new_block.hash = new_block.get_hash()
        self.chain.append(new_block)

    def to_json(self):
        return [vars(block) for block in self.chain]

    def __str__(self):
        return json.dumps(self.to_json(), indent=4)
    
    def proof_of_work(self, block):
        """Simple Proof-of-Work algorithm to find the proof (nonce)."""
        block.proof = 0
        computed_hash = block.get_hash()

        # Keep incrementing the proof until the hash meets the difficulty target
        while not computed_hash.startswith('0' * self.difficulty):
            block.proof += 1
            computed_hash = block.get_hash()

        return computed_hash
    
    def mine(self, data):
        # Creates a new block, mines it, and adds it to the chain.
        last_block = self.get_last_block()
        new_index = last_block.index + 1
        previous_hash = last_block.hash

        new_block = Block(new_index, data, previous_hash)

        final_hash = self.proof_of_work(new_block)

        new_block.hash = final_hash
        self.chain.append(new_block)

        print(f"Block #{new_index} mined with proof: {new_block.proof}")
        return new_block
    
    def export(self, f):    
        json.dump(self.to_json(), f, indent=4)



# BEGIN LEXICAL ANALYZER DEFINITION
reserved = {
    'block': 'BLOCK',
    'add'  : 'ADD',
    'print': 'PRINT',
    'view' : 'VIEW',
    'run'  : 'RUN',
    'mine' : 'MINE',
    'export' : 'EXPORT',
    'str'  : 'STR',
    'int'  : 'INT',
    'long' : 'LONG',
    'float': 'FLOAT',
    'List' : 'LIST',
    'Tuple': 'TUPLE',
    'Dict' : 'DICT',
    'block'  : 'BLOCK',
    'mine'   : 'MINE'
}

tokens = ['NUM', 'ASSIGN', 'TYPEASSIGN', 'SEPARATOR', 'LPAREN',
          'RPAREN', 'ID', 'STRING', 'UNCLOSED_STRING'] + list(reserved.values())

t_ignore = ' \t'

def t_COMMENT(t):
    r'//.*|/\*[\w\W]*\*/'
    pass

t_ASSIGN = r'='
t_TYPEASSIGN = r':'
t_SEPARATOR = r','
t_LPAREN = r'\('
t_RPAREN = r'\)'

def t_STRING(t):
    r'"[^"]*"'
    t.value = t.value[1:-1]  # strip quotes
    return t

def t_UNCLOSED_STRING(t):
    r'"[^\n"]*[ )\n]*' 
    t.type = 'UNCLOSED_STRING'
    t.lexer.lineno += t.value.count('\n')
    print(f"Lexical Error: Unclosed string starting at line {t.lineno}.")
    return t

def t_ID(t):
    r'[a-zA-Z][a-zA-Z0-9_]*'
    t.type = reserved.get(t.value, 'ID')
    return t

def t_NUM(t):
    r'[0-9]+'
    t.value = int(t.value)
    return t

def t_ignore_newline(t):
    r'\n+'
    t.lexer.lineno+=t.value.count('\n')

def t_error(t):
    print(f'Illegal character {t.value[0]!r}')
    t.lexer.skip(1)

lexer = lex.lex(optimize=0, lextab=None)
# END LEXICAL ANALYZER DEFINITION


#Testing Lexical Analysis

# textFile = open('Program_Test.txt', 'r')

# data = textFile.read()

# lexer.input(data)

# while True:
#     tok = lexer.token()
#     if not tok:
#         break
#     print(tok)

# END LEXICAL ANALYZER DEFINITION

#################################

# BEGIN SYNTAX ANALYSIS DEFINITION
blocks = {}
blockchain = Blockchain()

def p_start(p):
  'Start : block_list'
  p[0] = p[1]

def p_block_list(p):
    """block_list : block_def operations
                  | block_def operations block_list"""
    if len(p) == 3:
        p[0] = [p[1]] + p[2]
    else:
        p[0] = [p[1]] + p[2] + p[3]

def p_block_definition(p):
    'block_def : BLOCK ID ASSIGN LPAREN attributes RPAREN'

    block_name = p[2]
    atts = dict(p[5])

    if len(p) < 7:
        print(f"Syntax Error: ")

    if block_name in blocks:
        print(f"Semantic Error: Block '{block_name}' is already defined.")
        return

    valid_types = {"str", "int", "long", "float", "List", "Tuple", "Dict"}
    for name, typ in atts.items():
        if typ not in valid_types:
            print(f"Semantic Error: Invalid type '{typ}' in block {block_name}")
            return

    blocks[block_name] = {"attributes": atts, "data": []}
    print(f"Block '{block_name}' created with attributes: {atts}")
    p[0] = ("Block", block_name, atts)
   
def p_block_operations(p):
   '''operations : operation
                 | operations operation'''
   
   if len(p) == 2: p[0] = [p[1]]    # Single Operation
   else: p[0] = p[1] + [p[2]]       # Multiple Operations
   
def p_block_operation(p):
    '''operation : ADD ID ASSIGN LPAREN new_atts RPAREN
                | PRINT ID
                | RUN ID
                | EXPORT ID
                | VIEW ID
                | MINE ID'''
    
    operation = p[1].lower()
    block_name = p[2]
    block_data = blocks[block_name]
    block_instance = blocks.get(block_name)

    # ADD OPERATION
    if operation == "add":
        args = dict(p[5])
        if block_name not in blocks:
            print(f"Semantic Error: Block '{block_name}' not found.")
            return
        expected = blocks[block_name]["attributes"]

        # Type check
        for key, val in args.items():
            if key not in expected:
                print(f"Semantic Error: Unknown attribute '{key}' in block '{block_name}'")
                return
            expected_type = expected[key]
            if expected_type == "int" and not isinstance(val, int):
                print(f"Semantic Error: '{key}' should be int.")
                return
            if expected_type == "str" and not isinstance(val, str):
                print(f"Semantic Error: '{key}' should be str.")
                return

        blocks[block_name]["data"].append(args)
        print(f"Added data to block '{block_name}': {args}")

    # PRINT OPERATION
    elif operation == "print":
        print("Current Blockchain:")
        print(blockchain)

    # MINE OPERATION
    elif operation == "mine":
        if block_name not in blocks:
            print(f"Semantic Error: Block '{p[2]}' not defined.")
            return

        if block_instance:
            data_to_mine = block_instance["data"]
            
            if not data_to_mine:
                print(f"Warning: No data added to Block '{p[2]}' since last mine. Mining empty block.")

            blockchain.mine(data_to_mine) 
            block_data["data"] = [] 
            print(f"Block '{p[2]}' mined successfully!")
        
    # EXPORT OPERATION
    elif operation == "export":
        with open(f"blockchain/{block_name}_chain.json", "w") as f:
            blockchain.export(f)
        print(f"Blockchain exported as {block_name}_chain.json")
    
    # RUN OPERATION (DEMO)
    elif operation == "run":
        print(f"Hosting blockchain locally... (demo)")
   

def p_type(p):
    '''type : STR
            | INT
            | LONG
            | FLOAT
            | LIST
            | TUPLE
            | DICT'''
    
    p[0] = p[1]

def p_attribute(p):
   'attribute : ID TYPEASSIGN type'
   p[0] = (p[1],p[3])

def p_attributes(p):
   '''attributes : attribute
                 | attributes SEPARATOR attribute
   '''
   if len(p) == 4: 
      p[0] = p[1] + [p[3]]
   else: 
      p[0] = [p[1]]

def p_new_attribute(p):
    '''new_att : ID TYPEASSIGN STRING
               | ID TYPEASSIGN NUM
    '''
    value = p[3]

    p[0] = (p[1], value)

def p_new_attributes(p):
    '''new_atts : new_att
      	        | new_atts SEPARATOR new_att
    '''
    if len(p) == 4: p[0] = p[1] + [p[3]]
    else: p[0] = [p[1]]

def p_error(p):
    if p:
        print(f"Syntax Error: Unexpected token '{p.type}' ('{p.value}') at line {p.lineno}.")
    else:
        print(f"Syntax Error: Unexpected end of input (missing element or incomplete statement).")

# END SYNTAX ANALYSIS DEFINITION



################
## CALL PARSER
###############


def main():
  print("Initiating Parsing")

  # Build the lexer and parser
  lexer = lex.lex()
  parser = yacc.yacc()

  # Read the file
  with open("Program_Test.txt", "r") as f:
    data = f.read()

  # Parse the file
  parser.parse(data, lexer=lexer)
  
  print("Finalizing Parsing")

if __name__ == '__main__':
  main()
