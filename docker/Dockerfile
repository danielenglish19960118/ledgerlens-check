FROM python:3.12-slim
LABEL org.opencontainers.image.title="LedgerLens Invoice Checker" \
      org.opencontainers.image.description="Catch invoice math errors, tax mismatches and duplicate invoices before you pay" \
      org.opencontainers.image.author="Chenghan Yang" \
      org.opencontainers.image.licenses="MIT"
WORKDIR /app
COPY ledgerlens /app/ledgerlens
ENTRYPOINT ["python","-m","ledgerlens.cli"]
CMD ["--help"]
