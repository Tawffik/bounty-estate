// Joern sink query, JavaScript. Run: joern-parse <dir> -o cpg.bin && joern --script queries/js-sinks.sc
importCpg("cpg.bin")
val sinks = "exec|execSync|spawn|eval|Function|runInNewContext|write|send"
cpg.call.name(sinks).map(c =>
  s"RESULT\t${c.file.name.headOption.getOrElse("?")}\t${c.lineNumber.getOrElse(0)}\t${c.methodFullName}"
).l.foreach(println)
