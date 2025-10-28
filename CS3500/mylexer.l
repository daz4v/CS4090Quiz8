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

/* Build up from simple to complex */
INTEGER {SIGN}?{DIGIT}+
DECIMAL {INTEGER}\.{DIGIT}+
SCIENTIFIC {DECIMAL}E{INTEGER}
HEXADECIMAL  {HEXDIGIT}+H

/* ... other definitions ... */

%% /* ---- REGULAR EXPRESSIONS ---- */

/* Comments - handle first so they're ignored */
%.*$ { /* ignore comments */ }

/* Order: SCICONST, then DECCONST, then INTCONST */
{SCIENTIFIC} { cout << token_count++ << ": TOKEN: SCICONST LEXEME: " << yytext << endl; }
{DECIMAL} { cout << token_count++ << ": TOKEN: DECCONST LEXEME: " << yytext << endl; }
{INTEGER} { cout << token_count++ << ": TOKEN: INTCONST LEXEME: " << yytext << endl; }
{HEXADECIMAL} { cout << token_count++ << ": TOKEN: HEXCONST LEXEME: " << yytext << endl; }


/* Whitespace and newlines */
[ \t] { /* ignore whitespace */ }
\n { no_lines++; }

/* Catch-all for unrecognized characters */
. { cout << token_count++ << ": TOKEN: ? LEXEME: " << yytext << endl; }

%% /* ---- CODA ---- */

int main() {
    yylex();
    cout << no_lines << " lines processed." << endl;
    return 0;
}
