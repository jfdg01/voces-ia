# Issue tracker: GitHub

Las issues y las specs de esta repo son GitHub issues. Cada operación usa el CLI `gh`.

## Las convenciones

- **Crear una issue**: `gh issue create --title "..." --body "..."`. Un texto de varias líneas va en un heredoc.
- **Leer una issue**: `gh issue view <number> --json number,title,body,labels,comments`.
- **Listar las issues**: `gh issue list --state open --json number,title,body,labels,comments --jq '[.[] | {number, title, body, labels: [.labels[].name], comments: [.comments[].body]}]'`, con los filtros `--label` y `--state` que hagan falta.
- **Hacer una issue sub-issue de otra**: `gh issue create --parent <parent> ...`, o `gh issue edit <parent> --add-sub-issue <child>` después (`gh` 2.94+). Con un `gh` más viejo: `gh api --method POST repos/<owner>/<repo>/issues/<parent>/sub_issues -F sub_issue_id=<child-db-id>` (el database id, como en **Bloqueo** abajo). Sin sub-issues, pon `Part of #<parent>` al principio del texto de la hija.
- **Comentar una issue**: `gh issue comment <number> --body "..."`
- **Poner o quitar labels**: `gh issue edit <number> --add-label "..."` / `--remove-label "..."`
- **Cerrar**: `gh issue close <number> --comment "..."`

`gh` saca la repo de `git remote -v` cuando corre dentro de un clon.

## Los pull requests en el triage

**PRs as a request surface: no.** _(Pon `yes` si esta repo trata un PR externo como una petición de feature. `/triage` lee este flag.)_

## Cuando una skill dice "publish to the issue tracker"

Crea una GitHub issue.

## Cuando una skill dice "fetch the relevant ticket"

Léela como en **Leer una issue** arriba.

## Las operaciones de wayfinding

Las usa `/wayfinder`. El **mapa** es una sola issue, y cada ticket es una issue **hija**.

- **Mapa**: una issue con la label `wayfinder:map`, con las secciones Notes, Decisions-so-far y Fog en el texto. `gh issue create --label wayfinder:map`.
- **Ticket hijo**: una issue unida al mapa como GitHub sub-issue (ver **Hacer una issue sub-issue de otra**). Sin sub-issues, añade la hija a una task list del mapa, y pon `Part of #<map>` al principio del texto de la hija. Labels: `wayfinder:<type>` (`research`/`prototype`/`grilling`/`task`). Un ticket reclamado tiene asignado al dev que lo lleva.
- **Bloqueo**: las **issue dependencies** nativas de GitHub, la forma que se ve en la interfaz. Añade una arista con `gh api --method POST repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by -F issue_id=<blocker-db-id>`. `<blocker-db-id>` es el **database id** numérico del bloqueador (`gh api repos/<owner>/<repo>/issues/<n> --jq .id`), y _no_ el `#number` ni el `node_id`. GitHub da `issue_dependencies_summary.blocked_by`, que cuenta solo los bloqueadores abiertos. Sin dependencies, pon una línea `Blocked by: #<n>, #<n>` al principio del texto de la hija. Un ticket queda libre cuando cada bloqueador está cerrado.
- **La consulta de la frontera**: lista las hijas abiertas del mapa (`gh issue list --state open`, dentro de las sub-issues o la task list del mapa). Quita cada hija con un bloqueador abierto (`issue_dependencies_summary.blocked_by > 0`, o una issue abierta en la línea `Blocked by`) o con un asignado. Gana la primera en el orden del mapa.
- **Reclamar**: `gh issue edit <n> --add-assignee @me`, la primera escritura de la sesión.
- **Resolver**: `gh issue comment <n> --body "<answer>"`, después `gh issue close <n>`, y después añade un puntero de contexto (la idea y el enlace) a la sección Decisions-so-far del mapa.
