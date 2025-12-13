/* Name: Devin Aldenderfer */

/* ---- PREAMBLE ---- */
%{
#include <iostream>
#include <iomanip>
using namespace std;
int no_lines = 0;
int token_count = 0;
%}

/* ---- DEFINITIONS ---- */
%option noyywrap

DIGIT [0-9]
SIGN [+-]
HEXDIGIT [0-9A-F]
LETTER [a-zA-Z]
BINARYDIGIT [0-1]
KEYWORDS (DEFUN|IF|FI|ELSE|LOOP|POOL|PRINT)
DES (A|G|J|D|F|L)
MAN (A|K|M|N|Y)
OPERATORS (\+|\-|\*|\/|=|&|#|<|>)
PHONEONE \({DIGIT}{DIGIT}{DIGIT}\){DIGIT}{DIGIT}{DIGIT}\-{DIGIT}{DIGIT}{DIGIT}{DIGIT}
PHONETWO {DIGIT}{DIGIT}{DIGIT}\-{DIGIT}{DIGIT}{DIGIT}\-{DIGIT}{DIGIT}{DIGIT}{DIGIT}
PHONETHREE {DIGIT}{DIGIT}{DIGIT}\.{DIGIT}{DIGIT}{DIGIT}\.{DIGIT}{DIGIT}{DIGIT}{DIGIT}


/* Build up from simple to complex */
INTEGER {SIGN}?{DIGIT}+
DECIMAL {INTEGER}\.{DIGIT}+
SCIENTIFIC {DECIMAL}E(\-)?(0)*[1-9]+
HEXADECIMAL  {HEXDIGIT}+H
BINARY ({BINARYDIGIT}+)B
KEYWORD {KEYWORDS}
STRINGLITERAL \"[^\"\n ]*\"
CHARACTERLITERAL {HEXDIGIT}{HEXDIGIT}X
AIRCRAFTDESIGNATIONS {DES}{DIGIT}({DIGIT}?){MAN}({DIGIT}{DIGIT}?)?(\-{DES})? 
IDENTIFIER {LETTER}({LETTER}|{DIGIT})*
OPERATOR {OPERATORS}
PHONENUMBER ({PHONEONE}|{PHONETWO}|{PHONETHREE})

%% 


%.*$ { /* ignore comments */ }


{SCIENTIFIC} { cout << token_count++ << ": TOKEN: SCICONST LEXEME: " << yytext << endl; }
{DECIMAL} { cout << token_count++ << ": TOKEN: DECCONST LEXEME: " << yytext << endl; }
{INTEGER} { cout << token_count++ << ": TOKEN: INTCONST LEXEME: " << yytext << endl; }
{HEXADECIMAL} { cout << token_count++ << ": TOKEN: HEXCONST LEXEME: " << yytext << endl; }
{BINARY} { cout << token_count++ << ": TOKEN: BINCONST LEXEME: " << yytext << endl; }
{KEYWORD} { cout << token_count++ << ": TOKEN: KEYWORD LEXEME: " << yytext << endl; }
{STRINGLITERAL} { cout << token_count++ << ": TOKEN: STRCONST LEXEME: " << yytext << endl; }
{CHARACTERLITERAL} { cout << token_count++ << ": TOKEN: CHCONST LEXEME: " << yytext << endl; }
{AIRCRAFTDESIGNATIONS} { cout << token_count++ << ": TOKEN: AIRCRAFT LEXEME: " << yytext << endl; }
{IDENTIFIER} { cout << token_count++ << ": TOKEN: IDENT LEXEME: " << yytext << endl; }
{OPERATOR} { cout << token_count++ << ": TOKEN: OPERATOR LEXEME: " << yytext << endl; }
{PHONENUMBER} { cout << token_count++ << ": TOKEN: PHONE LEXEME: " << yytext << endl; }


[ \t] { /* ignore whitespace */ }
\n { no_lines++; }


. { cout << token_count++ << ": TOKEN: ? LEXEME: " << yytext << endl; }

%% /* ---- CODA ---- */

int main() {
    yylex();
    cout << no_lines << " lines processed." << endl;
    return 0;
}


