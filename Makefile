.PHONY: view-log
template-name:
	@echo "Photon Logbook template"

view-log:
	@python -c "from photolog.cli import inspect_storage; inspect_storage('data/sample_journal.json')"
