// Joern sink query, Java.
importCpg("cpg.bin")
val sinks = "exec|execute|executeQuery|executeUpdate|write|readObject|openConnection"
cpg.call.name(sinks).map(c =>
  s"RESULT\t${c.file.name.headOption.getOrElse("?")}\t${c.lineNumber.getOrElse(0)}\t${c.methodFullName}"
).l.foreach(println)
