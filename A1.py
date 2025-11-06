from ply import lex

tokens = ['ID', 'NUM', 'DECLARE', 'BEGIN', 'END', 'IF',
          'THEN', 'ELSE', 'ENDIF', 'DO', 'FOR', 'FROM',
          'TO', 'DOWNTO', 'ENDFOR', 'WHILE', 'REPEAT',
          'UNTIL', 'ENDWHILE', 'READ', 'WRITE', 'LBR',
          'RBR', 'COLON', 'SEMICOLON', 'COMA', 'ASSIGN',
          'EQ', 'NEQ', 'LEQ', 'GEQ', 'LT', 'GT', 'PLUS',
          'MINUS', 'MULT', 'DIV', 'MOD']

# Ignore whitespaces
t_ignore = ' \t'

# Ignore C-style comments
def t_COMMENT(t):
    r'//.*|/\*[\w\W]*\*/'
    pass


# Token matching rules are written as regexs
t_DECLARE = 'DECLARE'
t_BEGIN = 'BEGIN'
t_END = 'END'
t_IF = 'IF'
t_THEN = 'THEN'
t_ELSE = 'ELSE'
t_ENDIF = 'ENDIF'
t_DO = 'DO'
t_FOR = 'FOR'
t_FROM = 'FROM'
t_TO = 'TO'
t_DOWNTO = 'DOWNTO'
t_ENDFOR = 'ENDFOR'
t_WHILE = 'WHILE'
t_REPEAT = 'REPEAT'
t_UNTIL = 'UNTIL'
t_ENDWHILE = 'ENDWHILE'
t_READ = 'READ'
t_WRITE = 'WRITE'
t_LBR = r'\('
t_RBR = r'\)'
t_COLON = r':'
t_SEMICOLON = r';'
t_COMA = r','
t_ASSIGN = r':='
t_EQ = r'='
t_NEQ = r'!='
t_LEQ = r'<='
t_GEQ = r'>='
t_LT = r'<'
t_GT = r'>'
t_PLUS = r'\+'
t_MINUS = r'-'
t_MULT = r'\*'
t_DIV = r'/'
t_MOD = r'%'
t_ID = r'[a-z_]+'


def t_NUM(t):
    r'[0-9]+'
    t.value = int(t.value)
    return t


# Ignored token with an action associated with it
def t_ignore_newline(t):
    r'\n+'
    t.lexer.lineno += t.value.count('\n')


# Error handler for illegal characters
def t_error(t):
    print(f'Illegal character {t.value[0]!r}')
    t.lexer.skip(1)


lexer = lex.lex()

textFile = open('Program_Test.txt', 'r')

data = textFile.read()

lexer.input(data)

while True:
    tok = lexer.token()
    if not tok:
        break
    print(tok)



