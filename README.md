# GOATOOLS

GOATOOLS tests gene sets for Gene Ontology enrichment and visualizes relationships between ontology terms.

> If you use TAFFISH in your research, please [cite the TAFFISH paper](https://doi.org/10.1093/bioinformatics/btag825).

**TAFFISH Tool** · `goatools` · `1.6.13-r1` · [Upstream](https://github.com/tanghaibao/goatools) · [TAFFISH Hub](https://taffish.github.io/en/browse/)

**[Installation](#installation) · [Data and Databases](#data-and-databases) · [Quick Start](#quick-start) · [Usage](#usage) · [Inputs and Outputs](#inputs-and-outputs) · [Technical Details](#technical-details) · [Citation](#license-and-citation)**

## What's Included

GOATOOLS 1.6.13 provides ten Gene Ontology (GO) subcommands and a Python API.
Put the subcommand after `taf-goatools goatools`. To run a standalone script
or use the bundled Python 3.12 interpreter, put the script name or `python`
directly after `taf-goatools`.

| Task | Subcommands | Standalone scripts |
| --- | --- | --- |
| Test for enrichment and map terms to a GO slim | `find_enrichment`, `map_to_slim` | `find_enrichment.py`, `map_to_slim.py` |
| Inspect terms and their hierarchy | `prt_terms`, `wr_hier` | `wr_hier.py` |
| Group terms and compare GO lists | `wr_sections`, `compare_gos` | — |
| Draw GO graphs and term lineages | `go_plot`, `plot_go_term` | `go_plot.py`, `plot_go_term.py` |
| Convert NCBI Gene exports to Python modules | `ncbi_gene_results_to_python` | `ncbi_gene_results_to_python.py` |
| Query GOlr online | `fetch_associations` | — |

Graphviz renders plots to files without a desktop. The image includes
`goatools.test_data` and [four resource recipes](src/resource-catalog.json).
Supply your own production ontologies and annotations or install selected
snapshots with `goatools-resources`. The helper requires `--allow-network`
for downloads.

Keep originals outside the working directory. Check every output path,
including names the program generates. A command can overwrite an input
and still exit 0. Inspect all files from the run. For
`compare_gos`, use text output because workbook headings can mislabel GO IDs.

## Installation

New to TAFFISH? [Install TAFFISH](https://github.com/taffish/taffish-docs/blob/main/en/quick-start.en.md#install-taffish) and prepare a supported container backend first.

Container platforms: `linux/amd64`, `linux/arm64`.

Once indexed, install this version with the following commands.

```sh
taf update
taf install goatools 1.6.13-r1
```

## Data and Databases

<details>
<summary>Resources, Databases, and Platform</summary>

The image does not bundle production ontologies or annotations. Resource units are
individual fixed ontology/slim/GAF/GPAD/gene2go snapshots. Study lists and custom
id2gos tables remain project inputs. GOlr queries are explicitly online dynamic
results, not a reproducible global database.

The `goatools-resources` helper installs explicitly selected members, never a
whole family by default. Built-in recipes are:

| ID | Named file | Bytes |
| --- | --- | ---: |
| go-2026-08-05-basic | go-basic.obo | 32,227,785 |
| go-2026-08-05-basic-json | go-basic.json | 71,156,277 |
| go-2026-08-05-slim-generic | goslim_generic.obo | 125,864 |
| go-2026-08-05-yeast-gaf | YEAST-mod.gaf.gz | 2,249,310 |

These use the dated GO 2026-08-05 release, SHA256 and exact sizes. Ontology headers
identify 2026-07-26, which is distinct from the distribution date and app version.
Recipes reside in `src/resource-catalog.json`; the same file is frozen into the
wrapper and installed in the image. GO data are CC-BY-4.0, separate
from the software license; preserve attribution and cite the selected release.
See [GO terms and citation](https://geneontology.org/docs/go-citation-policy/).

#### Personal setup and administrator-once sharing

```sh
mkdir -p "$HOME/.local/share/taffish/databases"
cd "$HOME/.local/share/taffish/databases"
export TAFFISH_GOATOOLS_DB_AUTO_MOUNT=0
taf-goatools goatools-resources --db-root goatools --resource go-2026-08-05-basic --dry-run
taf-goatools goatools-resources --db-root goatools --resource go-2026-08-05-basic --allow-network
taf-goatools goatools-resources --db-root goatools --resource go-2026-08-05-slim-generic --allow-network
taf-goatools goatools-resources --db-root goatools --verify
unset TAFFISH_GOATOOLS_DB_AUTO_MOUNT
```

Each selected versioned member has its own subdirectory, original data bytes,
recipe, resource license, SHA256 inventory and READY receipt. Repeating a complete
installation verifies the entire existing resource root before skipping the selected member.
A corrupt sibling is rejected without changing any previously installed data. The helper never replaces an existing member,
even with `--force`; choose a new root to repair a corrupt installed member.
`--force` resets only a bad or partial download cache.
Use `--dry-run` to inspect a plan without writing files. An actual setup
attempt can leave a private cache directory and an empty `install.lock`
even if a missing download is refused and no data are installed.
Installation uses Linux directory descriptors to pin its resource root, private
cache and newly created staging directory. If a path is replaced during an
installation, it fails with a diagnostic and never follows that replacement for
cleanup. Unrecognized or identity-changed staging directories are retained for
inspection. Atomic no-replace publication also refuses an empty destination
created by another process. Host shares without Linux no-replace rename (including
Docker Desktop gRPC FUSE) use an exclusive new directory and hardlinks, with READY
committed atomically last. Automatic discovery and helper verification require that complete marker/inventory;
concurrent reads may fail closed while installation is in progress. A failed
uncommitted install removes only this transaction's files, never a foreign child.
The filesystem must support either no-replace rename or same-filesystem hardlinks.
These are packaging safety checks, not GO algorithms.

Administrators can run the same setup once under
`/usr/local/share/taffish/databases/goatools` or
`/opt/taffish/databases/goatools`. Prepare and authorize the writable parent
outside this app; it never runs sudo or changes existing directory ownership/mode.
New published directories are 0755 and files 0644, including with umask 077.
Consumers mount them read-only and need neither network nor write permission.

Setup is serialized by an advisory lock in a caller-owned private sibling
`.<root-name>.goatools-cache` directory. Downloads have bounded retries, resumable
partials and full SHA/size verification; a zero-byte partial restarts normally.
Invalid completed caches fail closed unless explicitly reset. Staging and final
members share a filesystem; publication is an atomic rename or READY-last commit. Peak per-member
space is cache + stage + 64 MiB reserve. Cache is reusable; retained verified
downloads consume approximately the installed data size again. SIGINT/TERM/HUP
must preserve existing members. SIGKILL may leave private staging or an incomplete
READY-last member; verification rejects an incomplete member and an administrator
must inspect it before reuse. Do not treat an unverified directory as installed.
Do not remove locks/caches while another installation runs.
Use one installer at a time across hosts and VMs. A macOS process holding
the lock did not exclude Docker Desktop's Linux guest in testing. Two
containers in the same guest did respect the lock.

#### Discovery, override, disable, and backend fallback

Priority: `TAFFISH_GOATOOLS_DB_PATH`, then
`~/.local/share/taffish/databases/goatools`, then `/usr/local/share/...`,
then `/opt/taffish/...`. The first existing root must pass schema-marker and
full inventory hashes; valid root symlinks are physically resolved, internal
symlinks and dangling roots are rejected. Partial catalogs are allowed only when
all installed members validate. No cross-root search or missing-member download
occurs. Shared storage is exposed at `/go-resources`; the caller still selects
the exact data file. Automatic validation requires host Python 3 (standard library
only, isolated mode). The frozen `src/resource_validation.py` is also copied into
the image and imported by the installer: both paths check the same recipe schema,
member ID/directory, filename, size, content SHA256, inventory, READY and license/source.
A renamed or re-signed but inconsistent member fails before mounting. A valid root
symlink is resolved physically; inner symlinks are rejected.
If host Python 3 is unavailable, disable discovery, use `goatools-resources --verify`
inside the container against an explicit read-only bind, then use that verified
root manually. Missing Python is an error, not permission to skip verification.

`TAFFISH_GOATOOLS_DB_AUTO_MOUNT=0` disables discovery for setup or manual paths.
`TAFFISH_GOATOOLS_DB_PATH="/absolute/prepared root"` overrides discovery.
Roots containing a colon or comma cannot use automatic mounts; use a safe alias
or backend-supported manual mapping instead.

| Capability | Docker | Podman | Apptainer |
| --- | --- | --- | --- |
| Select backend | TAFFISH_CONTAINER_BACKEND=docker | TAFFISH_CONTAINER_BACKEND=podman | TAFFISH_CONTAINER_BACKEND=apptainer |
| Automatic shared root | read-only volume | read-only volume | read-only bind |
| Manual read-only mapping | TAFFISH_DOCKER_RUN_ARGS="-v /srv/go:/go-resources:ro" | TAFFISH_PODMAN_RUN_ARGS="-v /srv/go:/go-resources:ro" | TAFFISH_APPTAINER_RUN_ARGS="--bind /srv/go:/go-resources:ro" |
| Setup parent mapping | TAFFISH_DOCKER_RUN_ARGS="-v /srv/taffish/databases:/install" | TAFFISH_PODMAN_RUN_ARGS="-v /srv/taffish/databases:/install" | TAFFISH_APPTAINER_RUN_ARGS="--bind /srv/taffish/databases:/install" |
| Offline policy | --network none | --network none | --net --network none (site permission required) |

For the setup mappings, disable discovery and pass `--db-root /install/goatools`.
Do not map only a read-only resource member or omit the writable sibling cache
parent. Project-local inputs in the working directory remain a backend-neutral
fallback. Apptainer requires native compatible Linux; macOS is not an Apptainer host.

#### Other fixed snapshots and online boundaries

`--recipe FILE.json` supports an explicitly chosen single resource without changing
the app. Required fields are `id`, `version`, `filename`, HTTPS `url`,
64-character lowercase `sha256`, positive `size` in bytes, `license` and
`attribution`. Use a new versioned ID for different bytes; do not repoint an old
identity. Inspect the built-in catalog for exact examples.
`--archive-dir DIR` supplies the original named files offline, with identical
SHA/size validation. A recipe records provenance, not an automatic license grant:
review the selected provider's terms before installation or site redistribution.

The built-in catalog is deliberately not a list of every organism. Other GO
GAF/GPAD/slim snapshots use the same locked recipe contract. NCBI gene2go uses a
mutable FTP/HTTPS endpoint: retain an exact snapshot, its digest/size, attribution
and applicable [NCBI policies](https://www.ncbi.nlm.nih.gov/home/about/policies/);
supply an offline archive when upstream no longer serves those bytes. Study
inputs and dynamic GOlr responses have no implied canonical global identity.

Upstream source files and algorithms are retained, but a separate Python startup
hook blocks legacy implicit resource I/O (`base.dnld_file`, HTTP/FTP fetches and
remote `nopen`). Legacy convenience calls for missing default or explicit local
OBO/annotation paths fail with `GOATOOLS_RESOURCE_MISSING` before a request or
download temporary is created. Ordinary local-file readers retain upstream errors.
Existing local inputs retain upstream behavior; no ontology, scoring or statistical
code is replaced. This guard is packaging policy, not an upstream algorithm patch.
Downloads belong to the explicit `goatools-resources` setup command:
without `--allow-network` it only reuses verified installed members/cache or
`--archive-dir` files. Opt-in downloads use the selected fixed recipe's HTTPS URL,
size and checksum and the explicit persistent `--db-root`; the flag does not enable
mutable analysis-time fallback. `--dry-run` reports the effective network policy.
Pass local paths and enforce offline backend policy for reproducible analysis.
`fetch_associations` sends its query to the configured GOlr endpoint. Server
availability, current content and completeness depend on the service. The
download policy leaves arbitrary user Python and shell networking unchanged.

</details>

## Quick Start

Provide local `go.obo`, one ID per line in `study.txt` and `population.txt`, and a gene-to-GO mapping in `association.txt` with semicolon-separated GO IDs. Use a fresh output path.

```sh
taf-goatools-v1.6.13-r1 goatools find_enrichment study.txt population.txt association.txt --annofmt=id2gos --obo=go.obo --outfile=goea.tsv
```

Open the new `goea.tsv` as a tab-separated table. Check the `# GO` IDs,
`ratio_in_study` and `ratio_in_pop` against the input lists. The
`p_uncorrected` column gives the raw p-value. Corrected p-values have
method-specific column names.

## Usage

### Usage and Command Mode

```sh
taf-goatools --help
taf-goatools --version
taf-goatools -- --help
taf-goatools -- --version
taf-goatools goatools help find_enrichment
taf-goatools find_enrichment.py --help
taf-goatools python analysis.py
```

Automatic command mode accepts a packaged executable. For upstream subcommands,
use `taf-goatools goatools subcommand ...`. A bare word can select an executable.
Paths in ordinary environment variables use shell quotes. For command arguments
containing spaces, preserve literal inner quotes through the wrapper:

```sh
taf-goatools goatools find_enrichment '"study set.txt"' population.txt association.txt \
  --annofmt=id2gos --obo=go.obo --outfile='"result table.tsv"'
```

### TAFFISH help

```sh
taf-goatools-v1.6.13-r1 --help
```

Once indexed, look up `goatools 1.6.13-r1` on [TAFFISH Hub](https://taffish.github.io/en/browse/) for the original help and available command previews.

## Inputs and Outputs

Study/population files contain one compatible gene identifier per line.
An id2gos association line is `gene1 GO:0000001;GO:0000002`; use the appropriate
`--annofmt` for GAF, GPAD or gene2go. Ontology and annotation releases,
species and identifier namespaces must be chosen explicitly and consistently.

```sh
taf-goatools goatools find_enrichment study.txt population.txt association.txt \
  --annofmt=id2gos --obo=/go-resources/go-2026-08-05-basic/go-basic.obo --outfile=goea.tsv
taf-goatools goatools plot_go_term /go-resources/go-2026-08-05-basic/go-basic.obo \
  --term=GO:0008135 --engine=pygraphviz --gml --output=lineage.svg
```

Use `--obo=/go-resources/go-2026-08-05-basic-json/go-basic.json` with the
separate fixed JSON member to read the same GO snapshot in OBO Graphs format.
The original ontology, slim and annotation member IDs remain unchanged.
Built-in IDs are reserved; use a new ID for a custom fixed recipe.

For `find_enrichment`, an `.xlsx` output requests a workbook.
The resource helper preserves original downloaded bytes. GOATOOLS `GafReader`
expects plain text, so decompress a GAF archive to a writable project directory
before passing it to the reader or enrichment command:

```sh
taf-goatools gzip -cd /go-resources/go-2026-08-05-yeast-gaf/YEAST-mod.gaf.gz > yeast.gaf
```

`--algorithm=elim` is separate from `--method` (multiple-testing correction).
Consult upstream help for the one-sided Fisher requirement and the interpretation
of additional correction on elim. TAFFISH does not choose scientific defaults
or certify a background population, evidence-code policy or annotation release.

#### Keep input and output paths distinct

Start in a fresh writable directory. Use copies of your inputs, keep the
originals elsewhere and choose separate, unused output names. Check all the
files written by this run, even when it fails. A zero exit status can also
leave an older file untouched.

Before running a command, check the paths below against each other, your
inputs and earlier results. These rules also apply to the standalone scripts
`plot_go_term.py`, `ncbi_gene_results_to_python.py` and `find_enrichment.py`.

- `plot_go_term --term` writes `GO_lineage.pdf` unless you set `--output`.
  With `--gml`, it also writes a graph beside the image by replacing the last
  extension with `.gml`. For example, `--output data.svg --gml` writes both
  `data.svg` and `data.gml`. Either the image or the graph can replace the OBO
  input and still return 0. Choose an image name that leaves both paths free.
- When neither `-o` nor `--outfile` takes effect, `ncbi_gene_results_to_python`
  writes a module for each existing input in the current working directory.
  It drops the directory and last extension from the input name. Repeated
  stems produce names such as `genes.py`, `genes1.py` and `genes2.py` in input
  order. The numbering does not protect old files. A table named `genes.py`
  can be replaced by its own module on exit 0. An explicit `-o` can also
  overwrite an input.
  With multiple inputs, the output option merges the tables into one module.
  Check every input before merging.

  Check the arguments the converter actually receives. A filename such as
  `--outfile` can select the next word as the output path. A standalone `--`
  ends option parsing. The converter can then treat `-o`, `--outfile`, their
  values and even `--help` as input filenames. The new path you entered may
  go unwritten while the converter uses an earlier output option or derives
  a name for each table. Either can overwrite an input and still exit 0.
  Work on copies. Give local files that look like options or `--` a `./`
  prefix (for example, `./--outfile` or `./--`) or use absolute paths.
  Quoting alone does not change how the converter reads these names.
  Reserve distinct unused paths for all modules and verify every file written.
- `find_enrichment` writes the comma-separated paths in one `--outfile` value
  from left to right. If a later directory is missing, the command can exit 1
  after replacing the study file with the first report. It does not roll back
  earlier writes. Check that every parent directory exists and is writable.
  Use distinct new paths and verify each report before keeping the set.
- `fetch_associations -o` rejects empty results or a returned row count equal
  to `--max_rows` before opening the file. Once writing starts, the old file
  is truncated. When the second row lacked `bioentity_label`, the command
  exited 1 and left only the first output row. Use a fresh path, discard
  failed output and verify the rows before replacing a previous file.
  These checks used a synthetic loopback service. Live GOlr was not tested.

Five native commands share an argument parser. The same rules apply to
`wr_hier.py` and `go_plot.py`. After reading the command line, the parser
drops empty single values and strips leading and trailing whitespace from
nonempty single strings. A whitespace-only string becomes an empty string
at that later step. Avoid both forms. The parser does not strip each member
of a GO list or the positional file list in `compare_gos`.

- `wr_hier` trims file arguments such as `-i`, `-o` and `--dag`. With
  `-i leaf.txt`, an output name with a space on each side of `leaf.txt`
  overwrote the input and returned 0. A padded DAG name can also read a
  different ontology. An empty `-o` can send the report to stdout, while
  spaces alone can cause a file error. An empty `-i` can select an entire
  small DAG. Integer zero can also drop `--max_indent` or `--dash_len`.
  Check the report. With `-f`, allow for an extra file even when using `-o`.
  Its name starts with `hier_`, uses the first starting ID without its
  colon and ends in `.txt` or `_up.txt`. When a small
  DAG provides the starting set, that first ID can vary. Sibling order can
  also vary. Compare complete parent paths when checking two reports.
- `go_plot` trims paths such as `--go_file`, `--obo`, `--gpad`, `--sections`
  and `--outfile`. An empty `--outfile` can cause a `KeyError`. Omitting it
  or passing a value that trims to `go_plot.png` can write a term-derived
  `GO_*.png` for one source term. Pick a different explicit path. With
  `--gene2go`, use the appropriate nonzero `--taxid`. Zero can be dropped.
- `compare_gos` can replace the trimmed `--ofile` and `--xlsx` paths and
  the workbook's companion file. For example, `old.xlsx` also writes
  `old_desc.txt`. Check all three names against your inputs and each other.
- `wr_sections` trims its single GO file, layout, text and Python paths.
  It reads an existing `--ifile` or creates it if missing. An empty
  `--ifile` can fail before writing. An empty `--ofile` can fail after
  creating the initial layout. An empty `--txt` can fail later still.
  With an empty `--txt` and `--py groups.py`, the command wrote
  `sections_in.txt`, replaced `sections.txt` and wrote `groups.py` before
  exiting 1. Inspect every file and discard incomplete results.
- `prt_terms` trims the single positional filename, `--name` and `--obo`.
  An empty filename can leave no selection. Verify the printed GO IDs.

For these commands, a single argument starting with a dash and containing
whitespace is split again, even if the shell passed one word. This can add
options or redirect output. Keep options separate from values containing
spaces, retain the inner quotes shown above and avoid these dash-led values.
Use `./` before local filenames that resemble options, `goatools` or the
command name. Leading program and command names can be skipped.

A standalone `-h` or `--help` anywhere in that argument list, even as a
value, can print help and exit 0 without updating files. Use
`go_plot --title=--help` for that literal title. Separately,
`find_enrichment` and `find_enrichment.py` treat standalone `--ev_help` and
`--ev_help_short` as evidence queries even after `--outfile`. They can leave
the previous report in place and return 0. Use `--outfile ./--ev_help` or
`--outfile ./--ev_help_short` for those literal filenames.

Use a readable path such as `--sections ./sections.txt` for grouping with
`go_plot`, `compare_gos` or `find_enrichment`. A missing bare name can
trigger a Python module import, which can execute code. Trimming can turn
a filename into such a name in the first two commands. Only use trusted
definitions and check the reported groups.

#### Check the correction and report

For `find_enrichment` with Holm-Sidak or Simes-Hochberg as the only correction,
the underscored method names shown in native help cause `UNRECOGNIZED METHOD`.
With the hyphenated method alone, filtering nonempty results can fail with
`NO PVAL(None)`. Both failures exited 1 before writing the report.
Use the hyphenated method with its underscored filter field. Verify the
`p_holm_sidak` or `p_simes_hochberg` column in the corresponding TSV.

```sh
taf-goatools goatools find_enrichment study.txt population.txt association.txt \
  --annofmt id2gos --obo go.obo --outfile holm.tsv --method holm-sidak --pval_field holm_sidak
taf-goatools goatools find_enrichment study.txt population.txt association.txt \
  --annofmt id2gos --obo go.obo --outfile simes.tsv --method simes-hochberg --pval_field simes_hochberg
```

`find_enrichment --outfile_detail detail.txt` can exit 0 without creating
`detail.txt` or changing an older copy, even with `--sections` and `--goslim`.
Avoid relying on this option. Grouped TXT, TSV and XLSX tables written by
`--outfile` summarize terms. They do not provide the advertised per-gene
report with section membership and term P-values.

#### Check term selections and plots

- `plot_go_term --description` and `plot_go_term.py --description` list
  the terms on stdout in primary GO ID order. Each term appears once in
  that list. With `--term`, the selected term also prints separately
  before drawing. Use `--description` alone when collecting the list.
  For individual descriptions, give `prt_terms` the GO IDs or a
  positional file containing one ID per line.
- `prt_terms` ignores the filename supplied by `-i` or `--ifile`. Using only
  that option to select terms can return 0 and print zero IDs. Check the
  printed IDs against your list.
- `go_plot -S` accepts a sections module but can silently produce the same
  ungrouped plot as a run without it. Use `--sections sections.txt` and put
  a compatible `goslim_generic.obo` in the working directory. Check the log
  for both the sections read and the local slim. Without that local file,
  the package blocks an implicit download with `GOATOOLS_RESOURCE_MISSING`.
- `go_plot --gpad -` reads standard input even if the dash has surrounding
  whitespace and a file with that name exists. Empty stdin can still yield
  a PNG and exit 0 with zero annotations. Pipe GPAD explicitly or pass a
  nonempty file such as `./data.gpad`. Use `./-` for a file named `-`.
  Check the reported source and `annotations READ` count against your data.

For the examples below, replace the GO ID with one in your local `go.obo`.
The grouping example also needs the local slim and sections file.

```sh
taf-goatools goatools prt_terms terms.txt --obo go.obo
taf-goatools goatools prt_terms GO:0000003 --obo go.obo
taf-goatools goatools plot_go_term go.obo --term GO:0000003 --output term.svg
taf-goatools goatools go_plot GO:0000003 --obo go.obo --sections sections.txt -o grouped.png
taf-goatools goatools go_plot GO:0000003 --obo go.obo --gpad - -o annotated.png < annotations.gpad
```

#### Protect existing outputs

Start with an empty output directory and keep inputs separate. Several native
commands overwrite outputs without confirmation. Check files even after exit 0.

- With no edges to draw, `plot_go_term` using pydot can write a blank image
  and a GML graph with zero nodes. This occurs for an isolated term or when
  both `--disable-draw-parents` and `--disable-draw-children` are used.
  Request `--engine=pygraphviz` and check for the selected term. Both SVG and
  GML contained it in the one-node tests. This also matters to Python callers
  using the same lineage renderer. Check edge direction before using GML
  for analysis. In a three-node lineage, pydot exported directed edges
  from parent to child. The pygraphviz GML represented the same connections
  as undirected edges.
- `wr_sections --xlsx=groups.xlsx` writes text reports but leaves the requested
  workbook absent or unchanged. Use the text files and verify their contents.
  `find_enrichment --outfile=goea.xlsx` writes an enrichment workbook.
- `ncbi_gene_results_to_python` prints `**ERROR-NOT FOUND` for missing files.
  If its sole input is missing, it can exit 0 without creating or updating
  the module. With multiple inputs and `-o` (`--outfile`), a partial set can
  replace an existing module with only the available records and exit 0.
  If all those inputs are missing, the command opens the target for writing,
  leaves only a header and exits 1 with `StopIteration`. This truncates any
  previous module. Check every input for readability first, use a fresh path
  and compare all generated GeneID keys with the full expected set before
  replacing a known good copy. Use full NCBI Gene TSV exports with the expected
  columns, including Aliases in column 7.

#### Compare GO lists using text

`compare_gos --xlsx` can exit 0 with **column headings that do not match
the data**. This happens with or without `--verbose` when the input filenames
are all distinct after removing directories and the final extension. In a
two-list test, the GO ID appeared under `is_usrgo` in the ordinary workbook
and under `NS` with `--verbose`. In that verbose row, the column labeled
`GO` contained the descendant count `1`. Reading by heading would treat
that count as an identifier. The membership marks were correct in both files.

Omit `--xlsx` and write a fresh text report with `--ofile`. Use two or more
lists with distinct names and one GO ID per line, plus matching local ontology
and slim files. For example, run this in the directory containing the inputs.

```sh
taf-goatools goatools compare_gos one.txt two.txt --obo=go.obo --slims=slim.obo --ofile=comp.txt
```

Check the GO IDs and leading marks in `comp.txt` against the original lists
in command-line order. `XX` means both lists, `X.` only the first and `.X`
only the second. If you used `--verbose`, distinguish group headings from
user terms using the report key. Avoid duplicate names such as `one.txt`
and `one.list`. The text key identifies both as `one`, even in separate
directories. The workbook's `*_desc.txt` explains marks but cannot correct
the headings.

## Technical Details

[Package manifest](taffish.toml) · Local candidate `1.6.13-r1` · Target image `ghcr.io/taffish/goatools:1.6.13-r1`

<details>
<summary>Package overview</summary>

`goatools` packages GOATOOLS for TAFFISH.

Package identity:

- name: `goatools`; command: `taf-goatools`; kind: `tool`
- version: `1.6.13-r1`; TAFFISH packaging license: Apache-2.0
- upstream: [GOATOOLS v1.6.13](https://github.com/tanghaibao/goatools/tree/v1.6.13)
- upstream commit: `f0e98862b92340fa69c02a3b548944c7248908e2`; upstream license: BSD-2-Clause
- native platforms: `linux/amd64`, `linux/arm64`

</details>

<details>
<summary>What This App Packages</summary>

The image includes the official PyPI wheel, Python 3.12, declared dependencies, the GOATOOLS
dispatcher and standalone commands, Graphviz, pydot, pygraphviz, NetworkX
(for GML export), pysolr (for the advertised GOlr command), curl and gzip.
The Python API and upstream `goatools.test_data` remain available.

This build uses the GOATOOLS 1.6.13 wheel unchanged. Two changes since
1.6.12 can affect which annotations enter an analysis.

- For id2gos input, supply the matching ontology with `--obo`. GOATOOLS
  accepts custom identifiers found in that ontology. Without a loaded
  ontology, the Python reader accepts a prefix of letters followed by a
  colon and seven digits. A well-formed ID missing from a loaded ontology
  is skipped. Check the reported annotation counts and warnings.
- In the Python API, `keep_ND=True` now retains ND annotations when you
  filter evidence codes with `ev_include` or `ev_exclude`, unless the
  exclusion covers ND. The default still drops ND. The command line
  offers `--ev_inc` and `--ev_exc` without a `keep_ND` switch.

The graph and reader behavior introduced in 1.6.12 continues.

- `GODag.write_dag()` sorts the primary GO IDs and prints each term once
  even if alternate IDs refer to the same term.
- When a reader loads several namespaces, `get_id2gos("BP")` now limits
  results to the biological process branch. Use `get_id2gos("all")` to
  retrieve all loaded branches.
- With `relationships=True`, `get_go2descendants` and `GoSubDag` include
  descendants reached through shared branches. Counts can change for
  analyses that previously missed some of these terms.
- A `part_of` and `has_part` cycle can make a term its own ancestor or
  descendant. Relationship depth excludes `has_part`. In the Python API,
  the four standard relationships (`part_of`, `regulates`,
  `negatively_regulates`, `positively_regulates`) select only those four
  when given explicitly. Use an acyclic graph for `elim`. If the selected
  relationships create a cycle, `elim` raises `ValueError`. Use
  `go-basic.obo` or omit `has_part` where appropriate.

As in 1.6.11, Python `GOEnrichmentStudy` counts each population ID once.
Check duplicates when comparing older results. The CLI reads the population
into a set. `plot_go_term` and `GODag.draw_lineage` default to pydot.
Use `--engine=pygraphviz` to choose the other CLI renderer.

</details>

<details>
<summary>Scope and Interfaces</summary>

Supported: enrichment, GO DAG traversal/semantic Python APIs, GO-list comparison,
GO slim mapping, GAF/GPAD/gene2go/id2gos input, hierarchy text, TSV/XLSX,
SVG/PNG and optional GML. Upstream commands include `compare_gos`,
`fetch_associations`, `find_enrichment`, `go_plot`, `map_to_slim`,
`ncbi_gene_results_to_python`, `plot_go_term`, `prt_terms`, `wr_hier`,
and `wr_sections`.

Graphviz renders files without a desktop. Open GML files in an external
application such as Cytoscape. GOATOOLS has no packaged GUI or service entry
point. Its example notebooks and external documentation site are optional.

</details>

<details>
<summary>Installation notes and alternatives</summary>

Once indexed, install this release from TAFFISH Hub.

```sh
taf install goatools 1.6.13-r1
```

For local candidate testing, run `taf build` in this repository and use
`target/taf-goatools-v1.6.13-r1` with the matching locally built image.
The results below refer to the local candidate.

</details>

<details>
<summary>Build, Image Size and Reproducibility</summary>

The official wheel, source distribution and explicit optional packages
have fixed URLs and SHA-256 digests. The complete [PyPI source distribution](https://files.pythonhosted.org/packages/5f/eb/9cfd16b703ed2bb22c6f8db6bc18406f4cc8543b8a7d50f8294aacecddbd/goatools-1.6.13.tar.gz)
has SHA-256 `470dd58444e97843ad3bbbdce78776ca0090a72ce89249b9d09faf01710176a4`.
The build verifies it and keeps a separate source subset without the
top-level `data/` and `tests/` fixtures. All other files retain their
original contents. The image carries the archive
`/opt/goatools/share/sources/goatools-1.6.13-source-subset.tar.gz` and its
own digest in the adjacent `GOATOOLS-SHA256SUMS`. Original URLs and the two
distinct source digests are recorded in `/opt/goatools/share/provenance/source.txt`.
Both native builds retained 200 of the 453 regular source files. The excluded
fixtures comprised 41 files under `data/` and 212 under `tests/`. The source
subset has SHA-256 `ca1703937cdec7f6027c837f1c187e52509d8251403a3beef5f39673eeacc1c3`.
The [installed wheel](https://files.pythonhosted.org/packages/c5/0e/a78bbbe1d80a434911fed212c2801a29eb1f429b585162f365f46704c3f8/goatools-1.6.13-py3-none-any.whl)
has SHA-256 `f13550f293ca372673c6074ae0407bfbaaa560502a4801a9ae7bbcf75f6a3868`.
All 163 files under its `goatools/` package match the installed files,
including `goatools.test_data`.

The base is pinned to a multi-platform digest. Transitive PyPI and Bookworm APT
resolution can still change. The inventories describe the tested builds.
The Dockerfile documents recovery steps. Never bypass an integrity check
or substitute new bytes under an old release. Future upstream retention is not
guaranteed by a successful current build.

The application venv removes generic dependency tests, venv pip/wheel, static
archives and bytecode, but preserves runtime imports, upstream example data, licenses,
source archives and inventories under `/opt/goatools/share`.
Build-time checks cover identity, imports, executable presence and library linkage.
Both native builds also passed post-build tests of numerical enrichment, CLI
formatting and rendering.
The uncompressed Docker images measured 576,066,487 bytes on amd64 and
608,867,711 bytes on arm64. The amd64 Apptainer SIF measured 178,491,392 bytes.

Scientific Python, upstream example data, source archives and license/provenance
material are retained. The image contains no build compiler or temporary build
tree. The remaining major dependencies support the advertised APIs.

</details>

<details>
<summary>Testing and Boundaries</summary>

The local development checks used small synthetic inputs. Seventeen of 18
planned workflows produced the expected results. The exception was
`compare_gos`. Both ordinary and verbose workbooks put GO IDs under the
wrong headings for distinct input names. The text reports matched the
membership of all input lists. The same defect appeared when running the
wheel directly without the download guard. Use text output for comparisons.

The 18 workflows include the resource installer, three regression checks from
1.6.12 and both changes in 1.6.13. We checked custom IDs against the loaded
ontology and read back annotation counts with and without ND retention.
Error handling, edge cases and additional output variants are
reported separately above. A successful process exit alone does not verify
that a requested output exists or contains the intended data.

| Native build | Backends checked | Offline checks |
| --- | --- | --- |
| linux/amd64 | Docker, Podman, Apptainer | Direct smoke and wrapper runs on all three, including resource mounts |
| linux/arm64 | Docker, Podman | Direct smoke and wrapper runs on both, including resource mounts |

Each backend ran one combined executable check and eleven independent smoke
commands without a network or production mount. Docker and Podman also ran
the same commands with a read-only root and a nonzero UID with no capabilities.
An ordinary Linux user ran the read-only SIF built from the same amd64 image.

Checks included classic and elim enrichment, duplicate population IDs, JSON
and OBO graphs, workbook contents, slim mapping, plots and GML, Python readers,
semantic similarity, missing inputs, damaged resources, interruption, recovery
and repeat installation. The wrappers used writable project directories for
outputs, dedicated scratch space for temporary files and read-only mounts for
verified resources. Setup writes to the resource root and its sibling cache.

A separate HTTPS test installed the 2026-08-05 generic slim from the catalog and verified
its 125,864 bytes by SHA-256. The other catalog entries were checked in the
plan and offline validation paths. A loopback server supplied synthetic GOlr
responses for a small successful query, an empty result and the row limit.
Production downloads for the three other entries,
live GOlr results and scientific validity were outside these checks.

</details>

## License and Citation

TAFFISH packaging: `Apache-2.0`.

Upstream license information: BSD-2-Clause.

Explicit optional packages,
Graphviz and their bundled components retain upstream licenses. The source subset, dependency archives,
licenses and package inventories are retained in the image.

Klopfenstein DV et al. GOATOOLS: A Python library for Gene Ontology analyses.
Scientific Reports. 2018;8:10872. https://doi.org/10.1038/s41598-018-28948-z

Upstream manual: https://github.com/tanghaibao/goatools/blob/v1.6.13/README.md

### Citing TAFFISH

Han K et al. [TAFFISH: shell-native command-level reproducibility for bioinformatics](https://doi.org/10.1093/bioinformatics/btag825). *Bioinformatics*. 2026;42(12):btag825.
