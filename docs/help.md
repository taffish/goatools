goatools 1.6.11-r1    Enrichment, GO slim mapping, ontology traversal and plots

Start here
  taf-goatools --help     Wrapper guide. --version gives its version, --compile the shell.
  taf-goatools -- --help  Native commands. Use -- --version for GOATOOLS.
  taf-goatools goatools help find_enrichment
  Include "goatools" before a subcommand. A bare word can select an executable.

Protect inputs and check new files
  Run in a fresh writable directory. Keep inputs separate from all outputs.
  wr_hier, go_plot, compare_gos, wr_sections and prt_terms (also wr_hier.py and
  go_plot.py) strip outer whitespace from single strings. Padded names can
  redirect reads or overwrite inputs on exit 0. Check wr_hier -f reports, default
  go_plot PNGs and the *_desc.txt beside a compare_gos workbook. Trust only known
  sections and modules. Use ./sections.txt to avoid importing code by name.
  Empty strings can drop inputs or options. Spaces alone become empty. Avoid both.
  Empty go_plot --outfile can fail. Empty wr_sections --txt can fail after writing text and Python.
  These seven split dash-led words containing whitespace. Pass quoted values separately.
  Even as a value, a separate -h or --help prints help and exits 0 with stale files.
  Use --title=--help for a literal title. Prefix local filenames with ./
  find_enrichment and find_enrichment.py also exit 0 with help and stale files
  for a separate --ev_help or --ev_help_short value. Use ./--ev_help for a file.
  wr_sections --xlsx can exit 0 with no workbook or a stale one. Use its text.
  compare_gos --xlsx can exit 0 with GO IDs under wrong headings, with or without
  --verbose, when all input names differ after dropping paths and final extensions.
  Use --ofile=comp.txt. Check GO IDs and X/. marks against the input lists in order.
  ncbi_gene_results_to_python can exit 0 with no module or a stale one if its
  sole input is missing. With multiple inputs and -o, a partial set can replace
  the module on exit 0. If all are missing, it can truncate the file and exit 1.
  Check each input is readable, use a new output path and verify all GeneIDs.

Local enrichment
  Use a local go.obo and matching study.txt and population.txt with one ID per
  line. Each association.txt row has the form "gene1 GO:0000001;GO:0000002".
  taf-goatools goatools find_enrichment study.txt population.txt association.txt --annofmt=id2gos --obo=go.obo --outfile=goea.tsv
  Use --outfile=goea.xlsx for a workbook or --obo=go-basic.json for a JSON DAG.
  For topology-aware scoring use --algorithm=elim. The default is classic.
  Python GOEnrichmentStudy now counts each population ID once. Check duplicates.
  For either method below alone, --method rejects underscores and needs the matching filter.
    --method holm-sidak --pval_field holm_sidak
    --method simes-hochberg --pval_field simes_hochberg
  find_enrichment --outfile_detail can exit 0 with no file or a stale one.
  Avoid this option. Grouped --outfile tables lack the per-gene detail report.
  Preserve inner quotes in arguments with spaces.
  taf-goatools goatools find_enrichment '"study set.txt"' population.txt association.txt --annofmt=id2gos --obo=go.obo --outfile='"result table.tsv"'

GO slim and graphics
  taf-goatools goatools map_to_slim go.obo slim.obo --term=GO:0000001
  taf-goatools goatools plot_go_term go.obo --term=GO:0000001 --wrap-width=12 --output=lineage.svg
  Select a term present in your DAG. Inspect stdout for slim ancestors.
  plot_go_term defaults to pydot. Add --gml for a graph to open in Cytoscape.
  An isolated term or both directions disabled can give a blank image and zero
  GML nodes even on exit 0. Use --engine=pygraphviz and check the selected node.
  On a multi-term OBO, --description in plot_go_term or plot_go_term.py can
  raise TypeError sorting terms before plotting. Omit --description to plot.
  prt_terms ignores -i and --ifile and can exit 0 showing 0 IDs. Pass GO IDs
  or a file with one ID per line to print descriptions.
  taf-goatools goatools prt_terms terms.txt --obo go.obo
  go_plot -S can exit 0 without grouping. Use --sections ./sections.txt with a
  goslim_generic.obo in the working directory. Check that sections were read.
  go_plot --gpad - reads stdin even if the dash has surrounding whitespace.
  Empty stdin can still yield a plot and exit 0 with 0 annotations. Pipe GPAD
  or use a path such as ./data.gpad and check the reported annotation count.

Prepare shared resources
  Supply files or install dated data first. fetch_associations queries GOlr online.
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
