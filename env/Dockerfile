# RubinLAT runtime container (M1a §8; hardened after audit run 2 finding 10).
# Uses the REAL explicit lock (URLs + md5), not the env export, and adds the
# pip-installed packages (threeml, fermipy) the conda lock cannot carry.
FROM condaforge/miniforge3:24.9.0-0

# 1. Reproducible conda layer from the explicit lock (265 pinned pkgs w/ md5).
COPY env/threeML.conda-explicit.lock /tmp/threeML.conda-explicit.lock
RUN conda create -n rubinlat --file /tmp/threeML.conda-explicit.lock

# 2. Pip layer for packages not in the conda lock (pinned).
COPY env/pip-requirements.txt /tmp/pip-requirements.txt
RUN conda run -n rubinlat pip install --no-deps -r /tmp/pip-requirements.txt

# 3. Dev/test deps for the contract suite.
RUN conda run -n rubinlat pip install --no-deps \
      "pytest==8.*" "jsonschema==4.23.*" "referencing>=0.35"

COPY code /opt/rubinlat/code
COPY code/vendor /opt/rubinlat/code/vendor
ENV PYTHONPATH=/opt/rubinlat/code
WORKDIR /opt/rubinlat

# Smoke test: the full contract suite must pass in the container.
RUN conda run -n rubinlat python -m pytest code/tests -q

ENTRYPOINT ["conda", "run", "-n", "rubinlat", "python"]
