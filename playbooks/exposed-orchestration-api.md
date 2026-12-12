---
name: exposed-orchestration-api
description: Use when a cluster or container orchestrator answers on the public internet - the Kubernetes API server, the kubelet, a Docker socket over TCP, a Nomad or Rancher endpoint - and the question is what an unauthenticated caller can read and whether the answer includes credentials for the workloads. The finding is the cluster, not the port.
triggers: [kubernetes api, kubelet, 10250, docker socket, 2375, orchestrator, cluster admin, service account token, nomad, rancher]
class: [axis gap: misconfiguration and exposed services; CWE-306 nearest]
owner: AT-06 class knowledge
used-by: infra
feeds: [playbooks/exposed-container-registry.md, playbooks/exposed-management-endpoint.md, playbooks/secret-scanning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/cloud-storage.md]
---

# exposed-orchestration-api

An orchestrator's API is the control plane: it starts workloads, reads their secrets and mounts their volumes. It is
designed to be reachable from inside the cluster and from an operator's network. When it answers from the public internet
with no credential, the whole cluster is one `kubectl` away, and the first thing in it worth reading is the secrets the
workloads are given.

## WHEN TO USE

- A port scan or a certificate-transparency search turns up `6443`, `8443`, `10250` (kubelet), `2375`/`2376` (Docker),
  `4646` (Nomad), `8080` on a host named like a control plane.
- A `/version`, `/healthz`, `/api`, `/api/v1/namespaces` path answers with a Kubernetes-shaped body, or `/pods` with a
  kubelet-shaped one.
- A host's TLS certificate carries a cluster DNS name (`*.svc`, `kube-apiserver`, a wildcard for a managed cluster).
- You are about to write "port open" as a finding and have not asked the API for anything.

## THE PRIMITIVE

The orchestrator's API is **an authenticated service whose authentication is often left off in a lab, a demo, or a cluster
behind a load balancer that someone later pointed at the internet**. There is no vulnerability in the software: the
anonymous role exists, and the question is what it is bound to. Kubernetes binds `system:anonymous` to
`system:unauthenticated` by default, and a cluster that adds `system:public-info-viewer` or, far worse, a permissive
`ClusterRoleBinding` for anonymous users, answers reads to anyone.

The measurement is therefore a **capability question, not a port question**: which verbs does the anonymous principal have,
on which resources. `GET /api/v1/namespaces` answering is one fact; `GET /api/v1/namespaces/<ns>/secrets` answering is the
finding, because a secret in a cluster is a credential for something outside it.

## THE REAL CASE

**HackerOne #455645, Snapchat, reported by txt3rob, submitted 2018-12-04.** The reporter's own summary: "During a
worldwide kubernetes scan with binaryedge.io i found a K8 exposed internal API endpoint without authorization to the
public. With access to this API I was able to run arbitrary code/jobs as a cluster-admin and gained access to credentials
with internal access to a significant number of instances." Snapchat's summary agrees and states the same impact in the
programme's own words. Read at https://hackerone.com/reports/455645

Two things in that record shape this file. The discovery was a **scan of the whole internet**, which means the class is
found by looking at addresses rather than by testing an application - the recon lane's output feeds this file directly. And
the impact chain is stated in the order it happened: API access, then arbitrary jobs as cluster-admin, then credentials
with access to many instances. The report does not stop at "the API was open"; it says what the API let it do. That is the
artifact this file asks for.

## THE TEST

**Before the first request, consult what already exists.** Read the programme's scope for infrastructure hosts - many
programmes scope only web applications and explicitly exclude cloud infrastructure, and a cluster API is infrastructure.
Then read the estate's own scan output rather than rescanning: on this estate the recon records already carry host and port
inventory, and a rescan of a cloud provider's ranges is both slow and, on some programmes, out of scope.

1. **The identity request, which is the whole test in one call.** `GET /version` (unauthenticated by design on most
   clusters) then `GET /api/v1/namespaces` and `GET /apis`. The first says what the software is; the second says whether the
   anonymous principal can list. A 401/403 with a Kubernetes `Status` body is the control: the API is there and refusing,
   which is a clean negative.
2. **The capability read, bounded.** Where listing works, ask for the resources that answer the capability question and
   nothing more: `GET /api/v1/namespaces/<ns>/pods`, `.../serviceaccounts`, and `.../secrets` **with
   `?limit=1`**. Record the count and the names, not the contents. One secret's `metadata.name` tells you what it is for;
   its `data` field is the credential and is not read.
3. **The kubelet arm, separately.** `10250/pods` answers with pod specs that include environment variables, which is a
   different exposure with a different fix. Record it as its own row, not as part of the API finding.
4. **The Docker arm, if `2375` answers.** `GET /version` and `GET /containers/json` are reads; `POST` anything is not. This
   file never starts, stops or deletes a container, and never execs into one.
5. **Name the boundary you did not cross.** The artifact says which verbs were available and which were not exercised: "list
   secrets worked; create a job was not attempted". That sentence is what keeps the report inside the programme's rules and
   is also the honest measure of impact.
6. **Credentials found are evidence, not access.** A service-account token in a pod spec is a credential for the cluster's
   own API; the finding is that it was readable. Using it to escalate is a second act with its own rules, and this file
   stops before it.

**Three outcomes, and the skill uses these three words.** **Closed** means the anonymous principal listed a resource that
carries credentials, with the 401 control on a sibling path or verb. **Clean negative** means every path refused with a
Kubernetes `Status` body, which proves the API is up and authenticated. **Unmeasured, blocker named** means the host is out
of scope, the API answers only from inside a network you do not have, or the programme forbids infrastructure testing.

**Artifact the attempt carries.** The version response, the paths and verbs that answered with the anonymous principal, the
resource names and counts (never secret contents), the refused sibling as the control, and the boundary statement naming
what was not attempted.

**Stop condition.** One cluster, one capability read, no write of any kind. No pod started, no container touched, no secret
read past its name, and no token used.

## THE CONTROL

- **The refused sibling.** `GET /api/v1/namespaces` answering 403 with a Kubernetes `Status` body while `/version` answers
  200 is a cluster with authentication, and it is the clean negative this class needs.
- **The write verb, never sent.** `POST` is the line: the artifact records that it was available and not attempted, which is
  both safer and more honest than a demonstration.
- **A different namespace.** Listing your own-namespace resources is not the same as listing `kube-system`; record which
  namespace answered.
- **The kubelet's own answer.** `10250/pods` refusing while the API lists is a cluster with one door open, not two.

## FALSE POSITIVES

- **`/version` answering.** Most clusters answer it unauthenticated by design; it is a lead, not a finding.
- **`/healthz` or `/livez` answering.** Liveness.
- **A 401 or 403 with a Kubernetes `Status` body.** Authentication is on and working.
- **A port open with no HTTP response.** A load balancer or a firewall in front of nothing.
- **A managed cluster's public endpoint with authentication.** Normal, and not a finding.
- **A read of public cluster info (`/api` discovery documents).** Discovery is unauthenticated on many clusters; the finding
  is a resource read.

## WHAT IT PAYS

The cluster, in one word. Secrets in a cluster are credentials for the databases, mail providers, object stores and third
parties the workloads talk to, so the chain from "anonymous can list secrets" to "customer data" is usually one hop. On a
managed estate the highest-value version of this is a service-account token with cloud permissions, because that reaches
the provider's API. The lowest-value version is a version string, which pays nothing and should be written as nothing.

## BENCHMARK

Accepted:

- The version response and the paths/verbs that answered anonymously.
- The resource names and counts, with secret contents unread.
- The refused sibling as the control.
- The boundary statement: which verbs were available and not exercised.
- The impact chain in the record's own order - read, then what the read allows, then what that reaches.

Rejected:

- "Port 6443 is open" with no API request.
- A `/version` answer filed as cluster exposure.
- A secret's contents pasted, or a token used.
- A workload started, a container exec'd into, or a resource deleted.
- A cluster API on a host outside scope.

## SOURCES

- [S1] https://hackerone.com/reports/455645 - the case this file is modelled on: an internal Kubernetes API reachable
  without authorization, found by a worldwide scan, arbitrary jobs run as cluster-admin, and credentials reaching a
  significant number of instances.
- [S2] https://kubernetes.io/docs/reference/access-authn-authz/authentication/ - Kubernetes authentication: the anonymous
  request, the `system:unauthenticated` group, and how anonymous access is enabled or disabled on the API server. The
  mechanism behind step 1 and the reason a 403 `Status` body is the control.
- [I] Candidate surfaces on this estate, read 2026-12-10: the programme's host inventory lives in the recon records, and no
  cluster or orchestrator host has been probed, so this class is unmeasured here rather than clean.
