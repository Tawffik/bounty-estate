// Joern sink query, PHP.
importCpg("cpg.bin")
val sinks = "query|get_results|get_var|exec|system|shell_exec|passthru|include|require|echo|unserialize|file_get_contents"
cpg.call.name(sinks).map(c =>
  s"RESULT\t${c.file.name.headOption.getOrElse("?")}\t${c.lineNumber.getOrElse(0)}\t${c.methodFullName}"
).l.foreach(println)
