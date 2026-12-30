SHELL := /bin/bash

.SILENT:

.PHONY: help
.DEFAULT_GOAL := help
help:
	@printf "\n"
	@printf "\033[36m╔═══════════════════════════════════╗\033[0m\n"
	@printf "\033[36m║      olshansky.info Blog          ║\033[0m\n"
	@printf "\033[36m╚═══════════════════════════════════╝\033[0m\n"
	@printf "\n"
	@printf "\033[1m=== 🚀 Hugo ===\033[0m\n"
	@printf "  \033[36mhugo_server\033[0m        Start local dev server on port 1313\n"
	@printf "  \033[36mtest_workflow\033[0m      Test GitHub Actions build locally\n"
	@printf "\n"
	@printf "\033[1m=== 📝 Content ===\033[0m\n"
	@printf "  new_blog / new_quote / new_excerpt  Create one entry and its draft PR\n"
	@printf "  \033[36mnew_tix\033[0m            Create a draft PR for any action in data/tix.json\n"
	@printf "                     make new_tix ACTION=TIT TITLE=\"...\" TEXT=\"...\"\n"
	@printf "  \033[36mmigrate_draft\033[0m      Preview a draft migration, add APPLY=1 to write it\n"
	@printf "                     make migrate_draft FILE=\"path/to/draft.md\"\n"
	@printf "  \033[36mnew_reading\033[0m        Create a local TodayIRead template\n"
	@printf "                     make new_reading TITLE=\"...\"\n"
	@printf "  \033[36mnew_book\033[0m           Create book review\n"
	@printf "  \033[36mnew_movie\033[0m          Create movie review\n"
	@printf "  \033[36mnew_tv_show\033[0m        Create TV show review\n"
	@printf "  \033[36madd_tags\033[0m           Update TIX topics or tag other content\n"
	@printf "                     make add_tags FILE=\"content/tix/my-post.md\"\n"
	@printf "  \033[36medit_post\033[0m          Edit/proofread a TIX entry\n"
	@printf "                     make edit_post FILE=\"content/tix/my-post.md\"\n"
	@printf "  \033[36madd_quote\033[0m          Add a dated quote\n"
	@printf "                     make add_quote TEXT=\"...\" AUTHOR=\"...\" DATE=YYYY-MM-DD\n"
	@printf "  \033[36madd_tix\033[0m            Add a dated entry to the ideas log\n"
	@printf "                     make add_tix TEXT=\"...\" TITLE=\"...\" DATE=YYYY-MM-DD\n"
	@printf "\n"
	@printf "\033[1m=== 📄 Resume ===\033[0m\n"
	@printf "  \033[36mresume_generate\033[0m    Generate cv/DanielOlshanskyResume.pdf from LaTeX\n"
	@printf "  \033[36mresume_clean\033[0m       Remove LaTeX auxiliary files\n"
	@printf "  \033[36mresume_deps\033[0m        Install LaTeX dependencies (BasicTeX)\n"
	@printf "\n"
	@printf "\033[1m=== 🤖 LLMs ===\033[0m\n"
	@printf "  \033[36mllms\033[0m               Build the site with llms.txt and llms-full.txt in public/\n"
	@printf "\n"
	@printf "\033[1m=== 🐍 Python (uv) ===\033[0m\n"
	@printf "  \033[36mpy_sync\033[0m            Sync the uv environment from uv.lock\n"
	@printf "  \033[36mtest\033[0m               Run capture tests with pytest\n"
	@printf "\n"
	@printf "\033[1m=== 🛠️  Maintenance ===\033[0m\n"
	@printf "  \033[36mtodo\033[0m               Find all TODO comments in codebase\n"
	@printf "  \033[36mfinish-branch-online\033[0m   Squash-merge the PR, update main, and delete the branch\n"
	@printf "  \033[36mfinish-branch-offline\033[0m  Squash into local main and delete only the local branch\n"
	@printf '                         Optional MESSAGE="subject" (offline only; default: latest commit)\n'
	@printf "  \033[36mtest-finish-branch\033[0m Test branch-finishing guards locally\n"
	@printf "\n"

#################
# Hugo
#################

.PHONY: hugo_server
hugo_server:
	@echo "Killing any existing Hugo server processes..."
	@pkill -f "hugo server" 2>/dev/null || true
	@sleep 1
	@echo "Cleaning previous Hugo build artifacts..."
	@rm -rf public resources/_gen
	@echo "Starting Hugo server on port 1313..."
	hugo server -D --port 1313 --baseURL "http://localhost:1313/"

.PHONY: test_workflow
test_workflow:
	@echo "=== Checking Hugo version ==="
	hugo version
	@echo ""
	@echo "=== Checking for submodules ==="
	git submodule status
	@echo ""
	@echo "=== Installing Node.js dependencies (if any) ==="
	@if [ -f package-lock.json ] || [ -f npm-shrinkwrap.json ]; then npm ci; else echo "No Node.js dependencies found"; fi
	@echo ""
	@echo "=== Building with Hugo (production environment) ==="
	HUGO_ENVIRONMENT=production HUGO_ENV=production hugo \
		--gc \
		--minify \
		--baseURL "http://www.olshansky.info/"
	@echo ""
	@echo "=== Build complete! Output in ./public ==="
	@ls -la public/ | head -10

#################
# Content
#################

# Each invocation creates one isolated content branch and draft PR.
CAPTURE_TARGETS := new_blog new_quote new_excerpt new_tix
.PHONY: $(CAPTURE_TARGETS)
# Preserve literal dollar amounts and Markdown before Make expands references.
export TITLE TEXT BODY_FILE SOURCE AUTHOR
$(CAPTURE_TARGETS): override TITLE := $(value TITLE)
$(CAPTURE_TARGETS): override TEXT := $(value TEXT)
$(CAPTURE_TARGETS): override BODY_FILE := $(value BODY_FILE)
$(CAPTURE_TARGETS): override SOURCE := $(value SOURCE)
$(CAPTURE_TARGETS): override AUTHOR := $(value AUTHOR)
$(CAPTURE_TARGETS):
	@uv run python scripts/content_pr.py $(patsubst new_%,%,$@)

.PHONY: migrate_draft
migrate_draft:
	@test -n "$$FILE" || { echo 'Usage: make migrate_draft FILE=path/to/draft.md [APPLY=1]'; exit 1; }
	@uv run python scripts/migrate_writing.py "$$FILE" $(if $(filter 1,$(APPLY)),--apply)

.PHONY: new_reading
new_reading:
	@./scripts/create_content.sh reading "$(TITLE)"

.PHONY: new_movie
new_movie:
	@if [ -z "$(TITLE)" ]; then \
		echo "Error: TITLE is required. Usage: make new_movie TITLE=\"Movie Name\""; \
		exit 1; \
	fi
	@./scripts/create_content.sh movie "$(TITLE)"

.PHONY: new_tv_show
new_tv_show:
	@if [ -z "$(TITLE)" ]; then \
		echo "Error: TITLE is required. Usage: make new_tv_show TITLE=\"Show Name\""; \
		exit 1; \
	fi
	@./scripts/create_content.sh tv_show "$(TITLE)"

.PHONY: new_book
new_book:
	@if [ -z "$(TITLE)" ]; then \
		echo "Error: TITLE is required. Usage: make new_book TITLE=\"Book Name\""; \
		exit 1; \
	fi
	@./scripts/create_content.sh book "$(TITLE)"

.PHONY: add_tags
add_tags:
	@if [ -z "$(FILE)" ]; then \
		echo "Error: FILE is required. Usage: make add_tags FILE=content/tix/my-post.md"; \
		exit 1; \
	fi
	@if [ ! -f "$(FILE)" ]; then \
		echo "Error: File '$(FILE)' not found"; \
		exit 1; \
	fi
	@echo "=== Generating tags for $(FILE) ==="
	@echo "$(FILE)" > .file && claude /add-tags && rm -f .file

.PHONY: edit_post
edit_post:
	@if [ -z "$(FILE)" ]; then \
		echo "Error: FILE is required. Usage: make edit_post FILE=content/tix/my-post.md"; \
		exit 1; \
	fi
	@if [ ! -f "$(FILE)" ]; then \
		echo "Error: File '$(FILE)' not found"; \
		exit 1; \
	fi
	@echo "=== Editing $(FILE) ==="
	@echo "$(FILE)" > .file && claude /edit-post && rm -f .file

.PHONY: add_quote
add_quote: export CAPTURE_TEXT := $(TEXT)
add_quote: export CAPTURE_AUTHOR := $(AUTHOR)
add_quote: export CAPTURE_DATE := $(DATE)
add_quote:
	@uv run python scripts/add_quote.py

.PHONY: add_tix
add_tix: export CAPTURE_TEXT := $(TEXT)
add_tix: export CAPTURE_TITLE := $(TITLE)
add_tix: export CAPTURE_DATE := $(DATE)
add_tix:
	@uv run python scripts/add_tix.py

#################
# Python (uv)
#################

.PHONY: py_sync
py_sync:
	@uv sync

.PHONY: test
test: test-finish-branch
	@uv run pytest

#################
# Resume
#################

.PHONY: resume_generate
resume_generate:
	@echo "=== Converting DanielOlshanskyResume.tex to PDF ==="
	@if ! command -v pdflatex >/dev/null 2>&1; then \
		echo "Error: pdflatex not found. Run 'make resume_deps' first."; \
		exit 1; \
	fi
	@cd cv && pdflatex -interaction=nonstopmode -halt-on-error DanielOlshanskyResume.tex > /dev/null 2>&1 || \
		(echo "Error: LaTeX compilation failed. Check cv/DanielOlshanskyResume.log for details." && exit 1)
	@cp cv/DanielOlshanskyResume.pdf static/pdfs/DanielOlshanskyResume.pdf
	@echo "=== PDF generated at cv/DanielOlshanskyResume.pdf and static/pdfs/DanielOlshanskyResume.pdf ==="

.PHONY: resume_clean
resume_clean:
	@echo "=== Cleaning LaTeX auxiliary files ==="
	@rm -f cv/*.aux cv/*.log cv/*.out cv/*.toc
	@echo "Done!"

.PHONY: resume_deps
resume_deps:
	@echo "=== Checking for pdflatex ==="
	@if command -v pdflatex >/dev/null 2>&1; then \
		echo "pdflatex already installed at $$(which pdflatex)"; \
	else \
		echo "pdflatex not found. Installing BasicTeX (~100MB download)..."; \
		echo "This may take a few minutes..."; \
		brew install --cask basictex; \
		echo ""; \
		echo "=== Installation complete! ==="; \
		echo ""; \
		echo "IMPORTANT: Update your PATH to use pdflatex"; \
		echo "Run one of the following:"; \
		echo ""; \
		echo "  # For current shell:"; \
		echo "  eval \"\$$(/usr/libexec/path_helper)\""; \
		echo ""; \
		echo "  # Or add to ~/.zshrc (permanent):"; \
		echo "  echo 'export PATH=\"/Library/TeX/texbin:\$$PATH\"' >> ~/.zshrc"; \
		echo "  source ~/.zshrc"; \
		echo ""; \
		echo "Then run: make resume_generate"; \
	fi

#################
# LLMs
#################

.PHONY: llms
llms:
	@hugo --environment production

#################
# Maintenance
#################

.PHONY: finish-branch-online finish-branch-offline test-finish-branch
# Only export the literal subject through the target-specific environment value.
unexport MESSAGE
finish-branch-online finish-branch-offline: export FINISH_MESSAGE := $(value MESSAGE)
finish-branch-online finish-branch-offline:
	@bash scripts/finish-branch.sh $(patsubst finish-branch-%,%,$@)

test-finish-branch:
	@bash scripts/test-finish-branch.sh

.PHONY: todo
todo:
	@echo "=== Searching for TODO items ==="
	@grep -rn "TODO" . \
		--exclude-dir=.git \
		--exclude-dir=node_modules \
		--exclude-dir=public \
		--exclude-dir=resources \
		--exclude-dir=vendor \
		--exclude="*.log" \
		--color=always || echo "No TODO items found"
