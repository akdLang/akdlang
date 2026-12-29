#include "../compiler.hpp"

auto Compiler::append(Module& m,const string& text) -> void {
  vector<SourceError> found;
  vector<Token> tokens;
  // An error in the main file leaves the constructor, and its module is gone by then.
  auto own=[&](const SourceError& e){Token at=e.token;at.module=m.imported?&m:nullptr;return SourceError(at,e.message,false);};
  try{tokens=lex(text,recover?&found:nullptr);}catch(const SourceError& e){throw own(e);}
  for(auto& e:found)errors.push_back(own(e));
  for(auto& token:tokens)token.module=&m;
  if(t.empty())t=std::move(tokens); // the main file, often the only one
  else t.insert(t.end(),make_move_iterator(tokens.begin()),make_move_iterator(tokens.end()));
 }

auto Compiler::relative(const Module& m,const Module& from) -> string {
  return filesystem::path(m.path).lexically_relative(filesystem::path(from.path).parent_path()).string();
 }

auto Compiler::unique(size_t at,const string& name) -> void {
  auto first=origin.find(name);
  if(!t[at].literal&&first!=origin.end()&&t[first->second].module!=t[at].module)
   errAt(at,{"nome repetido entre modulos: {0} em {1} e {2}",{name,place(first->second),place(at)}});
 }

auto Compiler::reaches(const Module* from,const Module* to,set<const Module*>& visited) -> bool {
  if(from==to)return true;
  if(!visited.insert(from).second)return false;
  for(auto& next:from->direct)if(reaches(next.first,to,visited))return true;
  return false;
 }

auto Compiler::unseen(const Module& owner,size_t at) -> void {
  set<const Module*> visited;
  const string where=relative(owner,modules.front());
  if(reaches(&owner,module,visited))errAt(at,{"{0} esta em {1}, que importa este arquivo",{t[at].s,where}});
  errAt(at,{owner.library.empty()?"{0} esta em {1}; importe \"{2}\"":"{0} esta em {1}; importe com IMPORT_LIB \"{2}\"",{t[at].s,where,relative(owner,*module)}});
 }
