# Glossary

| Term | Plain-language meaning | Data-engineering connection |
|---|---|---|
| Tensor | A typed multidimensional array | Like a dense, numerical table with explicit shape and device |
| Gradient | Sensitivity of an output to a small input or parameter change | Similar to tracking how an upstream change affects a downstream metric |
| Autograd | Automatic computation of gradients through recorded operations | A lineage graph for differentiable calculations |
| Embedding | A vector representation where useful similarity becomes geometric closeness | An indexable feature representation for unstructured records |
| Token | A model's basic text unit | A parsed unit whose schema depends on the tokenizer |
| Attention | Weighted mixing of information from different token positions | Dynamic, content-based joins across sequence positions |
| Inference | Using a trained model to produce outputs | Serving a transformation after its artifact is versioned |
| RAG | Retrieval of external context before generation | A query pipeline joining indexed documents to an LLM request |
| Chunk | A retrievable segment of a source document | A partition whose size affects recall, cost, and lineage |
| Vector database | Storage and search optimized for embedding similarity | An index serving approximate nearest-neighbor queries |
| Tool calling | A model selecting a structured function and arguments | A controlled interface between probabilistic decisions and deterministic systems |
| Agent | A loop that chooses actions, observes results, and updates state | An orchestrated workflow with nondeterministic routing |
| Evaluation | Measurement against explicit examples and metrics | Data-quality testing for an AI pipeline |
| Reproducibility | Ability to repeat an experiment under recorded conditions | Versioned code, data, configuration, dependencies, and seeds |
