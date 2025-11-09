import ply.lex as lex
import ply.yacc as yacc


# BEGIN LEXICAL ANALYZER DEFINITION
reserved = {
    'block': 'BLOCK',
    'var'  : 'VAR',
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
          'RPAREN', 'NE', 'LT', 'GT', 'LE', 'GE', 'PLUS', 'MINUS',
          'STAR', 'SLASH', 'COMMENT', 'WHITESPACE','ID', 'STRING'
          ] + list(reserved.values())

t_ignore = ' \t'

def t_COMMENT(t):
    r'//.*|/\*[\w\W]*\*/'
    pass

t_ASSIGN = r'='
t_TYPEASSIGN = r':'
t_SEPARATOR = r','
t_LPAREN = r'\('
t_RPAREN = r'\)'
t_NE = r'!='
t_LE = r'<='
t_GE = r'>='
t_LT = r'<'
t_GT = r'>'
t_PLUS = r'\+'
t_MINUS = r'-'
t_STAR = r'\*'
t_SLASH = r'/'

def t_STRING(t):
    r'"[^"]*"'
    t.value = t.value[1:-1]  # strip quotes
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

def p_start(p):
  'Start : block_def operations'
  p[0] = (p[1], p[2])

def p_block_definition(p):
   'block_def : BLOCK ID ASSIGN LPAREN attributes RPAREN'
   p[0] = ("block", p[2], p[5])
   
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
   
    if p[1] == "add":
      block_name = p[2]
      args = p[5]
      p[0] = ("AddOp", block_name, args)

    elif p[1] == "print":
      block_name = p[2]
      p[0] = ("PrintOp", block_name)

    elif p[1] == "run":
      block_name = p[2]
      p[0] = ("RunOp", block_name)

    elif p[1] == "export":
      block_name = p[2]
      p[0] = ("ExportOp", block_name)

    elif p[1] == "view":
      block_name = p[2]
      p[0] = ("ViewOp", block_name)

    elif p[1] == "mine":
      block_name = p[2]
      p[0] = ("MineOp", block_name)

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
    if isinstance(value,str) and value.startswith('"') and value.endswith('"'):
       value = value[1:-1]

    p[0] = (p[1], value)

def p_new_attributes(p):
    '''new_atts : new_att
      	        | new_atts SEPARATOR new_att
    '''
    if len(p) == 4: p[0] = p[1] + [p[3]]
    else: p[0] = [p[1]]

def p_error(p):
   print("Syntax Error", p)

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
