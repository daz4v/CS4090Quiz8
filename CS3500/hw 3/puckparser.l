/* Name: Devin Aldenderfer */

/* ---- PREAMBLE ---- */
%{
#include <iostream>
#include <iomanip>
#include "puckparser.tab.h"
using namespace std;


int line_num = 1;

//function prototype
void writeToken(const char* toktype);
%}

/* ----OPTIONS AND DEFINITIONS ---- */
%option noyywrap

WHITE [ \t]
DIGIT [0-9]
SIGN [+-]
LETTER [a-zA-Z]

%% /* -- REGULAR EXPRESSIONS ------ */

{WHITE}                     ;               /* ignore whitespace */
\n                          { line_num++; } /* count lines */

{SIGN}?{DIGIT}+             { writeToken("T_INTEGER"); return T_INTEGER; }
{SIGN}?{DIGIT}+\.{DIGIT}+   { writeToken("T_DECIMAL"); return T_DECIMAL; }
\"[^\"\n ]*\"               { writeToken("T_STRING"); return T_STRING; }


/* keyword tokens */
"IF"           { writeToken("K_IF"); return K_IF; }
"ELSE"         { writeToken("K_ELSE"); return K_ELSE; }
"FI"           { writeToken("K_FI"); return K_FI; }
"."            { writeToken("K_P"); return K_P; }
"LOOP"         { writeToken("K_LOOP"); return K_LOOP; }
"POOL"         { writeToken("K_POOL"); return K_POOL; }
"("            { writeToken("K_LPAREN"); return K_LPAREN; }
")"            { writeToken("K_RPAREN"); return K_RPAREN; }
"PRINT"        { writeToken("K_PRINT"); return K_PRINT; }


/* operator tokens */
"<-"          { writeToken("OP_ASSIGN"); return OP_ASSIGN; }
"~"           { writeToken("OP_NEG"); return OP_NEG; }
[<>=#]        { yyy_writeToken("OP_RELATION"); return OP_RELATION; }
[+\-&]|"OR"   { yyy_writeToken("OP_ADD"); return OP_ADD; }
[*/]|"AND"    { yyy_writeToken("OP_MULT"); return OP_MULT; }


/* Complex Tokens */
{SIGN}?{DIGIT}+             { writeToken("T_INTEGER"); return T_INTEGER; }
{SIGN}?{DIGIT}+\.{DIGIT}+   { writeToken("T_DECIMAL"); return T_DECIMAL; }
\"[^\"\n ]*\"               { writeToken("T_STRING"); return T_STRING; }
{LETTER}({LETTER}|{DIGIT}|\_)* { writeToken("T_IDENT"); return T_IDENT;}


%% /* -- EPILOGUE --------------------------------------------------------------------------- */

//Purpose: prints that a token was found 
void writeToken(const char* toktype) 
{ 
  cout << "TOKEN: "; 
  cout << left << setw(14) << toktype; 
  cout << "LEXEME: " << yytext << endl; 
} 