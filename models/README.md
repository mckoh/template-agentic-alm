# Modelfiles

This project uses two models. To ensure good model performance, I increase the models' context size and temperature individually. If possible (RAM capacity) a value of 32 x 1024 Tokens would be optimal. After experimenting on an Apple Silicone M4-Pro, the Size for Devstral was reduced to 25 x 1024 and that of Qwen to 15 x 1024 Tokens.

Use this to write the model manifests that are used by `/opencode.json`:

```shell
ollama create devstral-opencode -f models/Modelfile_devstral
ollama create qwen-opencode -f models/Modelfile_qwen
```

If you run `ollama list`, you should see `devstral-opencode` and `qwen-opencode` in the output list.
