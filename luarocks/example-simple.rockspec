package = "example"
version = "1.0-1"
source = {
   url = "git://github.com/user/example.git"
}
description = {
   summary = "An example Lua module",
   detailed = "A longer description",
   homepage = "https://github.com/user/example",
   license = "MIT"
}
dependencies = {
   "lua >= 5.1",
   "luasocket >= 2.0"
}
build = {
   type = "builtin",
   modules = {
      example = "src/example.lua"
   }
}
