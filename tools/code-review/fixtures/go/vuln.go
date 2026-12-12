package handlers

import (
	"encoding/json"
	"net/http"
)

type transferRequest struct {
	OrgID  string `json:"org_id"`
	Amount int    `json:"amount"`
}

func Transfer(w http.ResponseWriter, r *http.Request) {
	var req transferRequest
	if err := json.NewDecoder(r.Body).Decode(&req); err != nil {
		http.Error(w, "bad request", http.StatusBadRequest)
		return
	}

	org, err := repo.GetOrg(req.OrgID) // planted:tenant
	if err != nil {
		http.Error(w, "not found", http.StatusNotFound)
		return
	}
	_ = org
}
