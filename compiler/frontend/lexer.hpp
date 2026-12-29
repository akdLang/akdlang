#pragma once

#include "../diagnostics/message.hpp"

inline bool compoundToken(const string& s){
 return s.size()==2 && s[1]=='=' && string_view("+-*/%^").find(s[0])!=string_view::npos;
}
vector<Token> lex(const string&,vector<SourceError>* diagnostics=nullptr);
