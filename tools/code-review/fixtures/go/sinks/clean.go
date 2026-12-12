package sinks

import (
	"database/sql"
	"html/template"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
)

var allowed = map[string]bool{"uptime": true}

func Run(w http.ResponseWriter, r *http.Request) {
	cmd := r.FormValue("cmd")
	if allowed[cmd] {
		exec.Command(cmd, "-p").Run()
	}

	rows, _ := db.Query("SELECT * FROM users WHERE name = $1", r.FormValue("name"))

	bio := template.HTMLEscapeString(r.FormValue("bio"))
	page := bio

	base, _ := filepath.Abs("/srv/data")
	target, _ := filepath.Abs(filepath.Join(base, filepath.Base(r.FormValue("file"))))
	if len(target) > len(base) && target[:len(base)] == base {
		os.Open(target)
	}

	_ = rows
	_ = page
	_ = sql.ErrNoRows
}
