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
    r'[a-zA-Z][a-zA-Z0-9_]+'
    if t.value in reserved:
        t.type = reserved.get(t.value, 'ID')
        return t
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

# END LEXICAL ANALYZER DEFINITION

#################################

# BEGIN SYNTAX ANALYSIS DEFINITION
blocks = {}

def p_start(p):
  'Start : block_def operations'
  p[0] = (p[1], p[2])

def p_block_definition(p):
   'block_def : BLOCK ID ASSIGN LPAREN attributes RPAREN'
   p[0] = ("Block", p[2], p[5])
   
def p_block_operations(p):
   '''operations : operation
                 | operations operation'''
   pass
   
def p_block_operation(p):
    '''operation : ADD ID ASSIGN LPAREN new_atts RPAREN
                | PRINT ID
                | RUN ID
                | EXPORT ID
                | VIEW ID
                | MINE ID'''
    pass

def p_type(p):
    '''type : STR
            | INT
            | LONG
            | FLOAT
            | LIST
            | TUPLE
            | DICT'''
    pass
    
def p_attribute(p):
   'attribute : ID TYPEASSIGN type'
   pass
   

def p_attributes(p):
   '''attributes : attributes SEPARATOR attributes
                 | attribute
   '''
   pass

def p_new_attribute(p):
    '''new_att : ID TYPEASSIGN STRING
               | ID TYPEASSIGN NUM
    '''
    pass

def p_new_attributes(p):
    '''new_atts : new_att
      	        | new_atts SEPARATOR new_att
    '''
    pass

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
  with open("Program_Test_1.txt", "r") as f:
    data = f.read()

  # Parse the file
  parser.parse(data, lexer=lexer)
  
  print("Finalizing Parsing")

if __name__ == '__main__':
  main()
