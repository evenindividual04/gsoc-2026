# Makefile for LaTeX Report Compilation

.PHONY: all clean cleanall view

# Main target
all: report.pdf

# Compile the report
report.pdf: report.tex references.bib sections/*.tex appendices/*.tex
	@echo "Compiling LaTeX report..."
	@pdflatex -interaction=nonstopmode report.tex
	@bibtex report
	@pdflatex -interaction=nonstopmode report.tex
	@pdflatex -interaction=nonstopmode report.tex
	@echo "Compilation complete: report.pdf"

# Quick compilation (single pass, for testing)
quick: report.tex
	@pdflatex -interaction=nonstopmode report.tex

# Clean auxiliary files
clean:
	@echo "Cleaning auxiliary files..."
	@rm -f *.aux *.log *.out *.toc *.bbl *.blg *.lot *.lof
	@rm -f sections/*.aux appendices/*.aux
	@echo "Clean complete."

# Clean everything including PDF
cleanall: clean
	@rm -f report.pdf
	@echo "All files cleaned."

# Open PDF (macOS)
view: report.pdf
	@open report.pdf

# Help
help:
	@echo "Available targets:"
	@echo "  make         - Compile the full report (default)"
	@echo "  make quick   - Single-pass compilation (for testing)"
	@echo "  make clean   - Remove auxiliary files"
	@echo "  make cleanall- Remove all generated files including PDF"
	@echo "  make view    - Open the PDF (macOS)"
	@echo "  make help    - Show this help message"
