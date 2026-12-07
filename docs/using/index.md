# Using RubinLAT

RubinLAT can be explored through stored results before you set up a science run. Choose the task you want to complete:

| Task | Start here |
|---|---|
| Understand a follow-up result | [Quick start](../quickstart.md) and [worked examples](../examples/index.md). |
| Prepare a local installation | [Installation](../installation.md), including the distinction between documentation and science environments. |
| Poll, schedule and process events | [Running the pipeline](pipeline.md). |
| Look up a command or setting | [CLI](../reference/cli.md) and [configuration](../reference/configuration.md). |
| Inspect record fields or science settings | [Schema](../reference/schema.md), [recipe tables](../reference/recipes.md) and [recorded rulings](../reference/rulings.md). |
| Work with the Python interfaces | [API reference](../reference/api.md). |

Science commands require a working Fermitools environment and the appropriate inputs. Prepared-input commands consume existing LAT data; the daemon can download data after polling Orcus. Examples use an explicitly selected data root and do not assume that a clone contains live state.

```{toctree}
:maxdepth: 1

pipeline
```
