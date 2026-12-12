package sinks

import (
	"database/sql"
	"fmt"
	"html/template"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
)

func Run(w http.ResponseWriter, r *http.Request) {
	cmd := r.FormValue("cmd")
	exec.Command("sh", "-c", cmd).Run() // planted:cmdi

	name := r.FormValue("name")
	rows, _ := db.Query(fmt.Sprintf("SELECT * FROM users WHERE name = '%s'", name)) // planted:sql

	bio := r.FormValue("bio")
	page := template.HTML(bio) // planted:html

	file := r.FormValue("file")
	os.Open(filepath.Join("/srv/data", file)) // planted:path

	_ = rows
	_ = page
}
