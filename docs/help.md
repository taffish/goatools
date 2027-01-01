goatools 1.6.13-r1    Enrichment, GO slim mapping, ontology traversal and plots
  taf-goatools --help     Wrapper guide. --version gives its version, --compile the shell.
  taf-goatools -- --help  Native commands. Use -- --version for GOATOOLS.
  Include "goatools" before a subcommand. A bare word can select an executable.
Protect inputs and check all files even after failure
  Use copies in a fresh writable directory. Keep originals elsewhere. Reserve
  distinct unused paths for all outputs. Warnings also apply to matching .py scripts.
  wr_hier, go_plot, compare_gos, wr_sections and prt_terms trim single strings.
  Padded names can redirect reads or overwrite inputs on exit 0. Check wr_hier -f
  reports, default go_plot PNGs and *_desc.txt beside a compare_gos workbook.
  Trust only known sections and modules. Use ./sections.txt to avoid imports.
  Empty strings can drop inputs or options. Spaces alone become empty. Avoid both.
  Empty go_plot --outfile can fail. Empty wr_sections --txt can fail after writing text and Python.
  These commands split dash-led words containing whitespace. Pass quoted values separately.
  Even as a value, a separate -h or --help prints help and exits 0 with stale files.
  Use --title=--help for a literal title. Prefix local filenames with ./
  wr_sections --xlsx can exit 0 with no workbook or a stale one. Use its text.
  compare_gos --xlsx can exit 0 with GO IDs under wrong headings, with or without
  --verbose, when all input names differ after dropping paths and final extensions.
  Use --ofile=comp.txt. Check GO IDs and X/. marks against the input lists in order.
  ncbi_gene_results_to_python and its .py script can read filenames as options. Use copies. Prefix names with ./ or use absolute paths.
  Check the actual arguments. A standalone -- ends options. Later -o, --outfile, their values or --help can be input names.
  A new target may go unwritten. Any active -o (even an earlier one) or derived name can overwrite inputs or old modules on exit 0.
  Without an active -o it writes one .py per table in the working directory, stripping paths and final extensions.
  Repeated stems yield genes.py, genes1.py, etc. A missing sole input can leave no module or a stale one on exit 0.
  Missing merge inputs can leave a subset (exit 0) or truncate the module to a header if all are missing (exit 1). Check inputs, files written and GeneIDs.

Local enrichment
  Use matching go.obo, study.txt and population.txt (one ID per line in both lists).
  Each association.txt row has the form "gene1 GO:0000001;GO:0000002".
  taf-goatools goatools find_enrichment study.txt population.txt association.txt --annofmt=id2gos --obo=go.obo --outfile=goea.tsv
  find_enrichment writes comma-separated --outfile paths in order. A later failure
  can exit 1 after overwriting an input. No rollback. Check every path before use.
  A separate --ev_help or --ev_help_short value can print help and exit 0 with
  stale files. Use ./--ev_help for a file. Supply exact custom id2gos terms via --obo.
  Use --outfile=goea.xlsx for a workbook or --obo=go-basic.json for a JSON DAG.
  The default is classic. For --algorithm=elim use an acyclic graph like go-basic.obo.
  In Python, omit has_part if it creates a cycle. Check duplicate IDs.
  For either method below alone, --method rejects underscores and needs the matching filter.
    --method holm-sidak --pval_field holm_sidak
    --method simes-hochberg --pval_field simes_hochberg
  Avoid --outfile_detail (exit 0 with no file or a stale one). Grouped --outfile
  tables lack per-gene detail. Preserve inner quotes in arguments with spaces.
  taf-goatools goatools find_enrichment '"study set.txt"' population.txt association.txt --annofmt=id2gos --obo=go.obo --outfile='"result table.tsv"'

GO slim and graphics
  taf-goatools goatools map_to_slim go.obo slim.obo --term=GO:0000001
  taf-goatools goatools plot_go_term go.obo --term=GO:0000001 --wrap-width=12 --output=lineage.svg
  Choose a term in your DAG. Check stdout for slim ancestors. plot_go_term writes
  GO_lineage.pdf by default. With --gml it also replaces the image suffix with
  .gml for a Cytoscape graph. Either file can overwrite the OBO input on exit 0.
  Choose --output so both paths are free. With pydot (default), an isolated term
  or both directions disabled can give a blank image and zero GML nodes on exit 0.
  Use --engine=pygraphviz and check the node. --description lists terms once in
  GO ID order. Add --term to print the query term again and draw its lineage.
  prt_terms ignores -i and --ifile (exit 0 with 0 IDs). Pass IDs or a file with one ID per line.
  taf-goatools goatools prt_terms terms.txt --obo go.obo
  go_plot -S can exit 0 ungrouped. Use --sections ./sections.txt with a local
  goslim_generic.obo in the working directory. Check that sections were read.
  go_plot --gpad - reads stdin even with spaces around the dash. Empty stdin can
  yield a plot and exit 0 with 0 annotations. Pipe GPAD or use ./data.gpad and verify the count.

Prepare shared resources
  fetch_associations queries GOlr online. Tested on loopback only. A row missing
  bioentity_label can truncate old -o output, leave partial data and exit 1. Zero
  or exactly --max_rows rows fail before writing. Verify new files. Discard failures.
  Members include go-2026-08-05-basic (OBO), go-2026-08-05-basic-json (JSON),
  go-2026-08-05-slim-generic and go-2026-08-05-yeast-gaf.
  mkdir -p "$HOME/.local/share/taffish/databases" && cd "$HOME/.local/share/taffish/databases"
  export TAFFISH_GOATOOLS_DB_AUTO_MOUNT=0
  taf-goatools goatools-resources --db-root goatools --resource go-2026-08-05-basic --dry-run
  taf-goatools goatools-resources --db-root goatools --resource go-2026-08-05-basic --allow-network
  taf-goatools goatools-resources --db-root goatools --resource go-2026-08-05-slim-generic --allow-network
  taf-goatools goatools-resources --db-root goatools --verify
  unset TAFFISH_GOATOOLS_DB_AUTO_MOUNT
  cd -
  taf-goatools goatools map_to_slim /go-resources/go-2026-08-05-basic/go-basic.obo /go-resources/go-2026-08-05-slim-generic/goslim_generic.obo --term=GO:0008135
  Use --archive-dir DIR for offline archives or --recipe FILE for other snapshots.
  Install the yeast member separately before decompressing it in your project.
  taf-goatools gzip -cd /go-resources/go-2026-08-05-yeast-gaf/YEAST-mod.gaf.gz > yeast.gaf
  Use one installer across hosts or VMs. Verify after interruption before retrying.
  --force resets bad cache entries only. Use a new root for a corrupt install.

Discovery and manual mounts
  Host Python 3 must verify the first root for read-only mounting at /go-resources.
  Search order is TAFFISH_GOATOOLS_DB_PATH, the personal path above,
  /usr/local/share/taffish/databases/goatools and /opt/taffish/databases/goatools.
  export TAFFISH_GOATOOLS_DB_PATH="/absolute/prepared root"
  For manual access disable discovery and choose only the matching backend option.
  export TAFFISH_GOATOOLS_DB_AUTO_MOUNT=0
  export TAFFISH_DOCKER_RUN_ARGS="-v /srv/go:/go-resources:ro"
  export TAFFISH_PODMAN_RUN_ARGS="-v /srv/go:/go-resources:ro"
  export TAFFISH_APPTAINER_RUN_ARGS="--bind /srv/go:/go-resources:ro"
  taf-goatools goatools-resources --db-root /go-resources --verify
  For installation bind the writable parent and use a subdirectory as --db-root.
  TAFFISH_CONTAINER_BACKEND=docker taf-goatools goatools help find_enrichment
  TAFFISH_CONTAINER_BACKEND=podman taf-goatools goatools help find_enrichment
  TAFFISH_CONTAINER_BACKEND=apptainer taf-goatools goatools help find_enrichment
  Images support linux/amd64 and linux/arm64. Apptainer needs compatible Linux.
  taf-goatools goatools-resources --help
