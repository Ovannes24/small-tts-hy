# Сборка и обучение

Работайте в копии `dev` в чистой папке. Для переупаковки имеющихся неквантованных весов нужны только Python и NumPy:

```sh
python3 pack.py
python3 build.py
```

Скопируйте полученные `small_hy.py` и `index.html` в корень. `front` и `back` — части автономного Python-файла, `engine` и `template.html` — исходники браузерного варианта. `build.py` переносит таблицы, масштабы и веса из собранного Python-файла.

## Обучение с нуля (не нужно для синтеза)

В отдельном окружении Linux x86-64 с Python 3.10 установите numpy, scipy, numba, onnxruntime, onnx==1.17.0, piper-phonemize==1.1.0. Сохраните копию исходного `model.npz`: обучение перезапишет его. Используйте пустую папку `data`, не переиспользуйте `al.onnx`, `infos` и `Y.npy` из прошлых сеансов. Файл `infos` создаётся локально и содержит pickle, используйте только свой файл.

```sh
base=https://huggingface.co/rhasspy/piper-voices/resolve/main/hy/hy_AM/gor/medium/hy_AM-gor-medium.onnx
curl -fL "$base" -o hy.onnx
curl -fL "$base.json" -o hy.json
sha256sum hy.onnx hy.json
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 gen.py
python3 analyze.py
python3 fit.py
python3 pack.py
python3 build.py
```

SHA-256 входных файлов при разработке:

```
1c91fc33fecbbfc6b7921f9d11fd7487a859053a3a1987147f5c361155b89e7c  hy.onnx
01a8458d4ff226fac1b7dc7b1f619851fdbc8a9bd09d6a604e65e304c9600c2e  hy.json
```

Для выравнивания `teacher.py` открывает в локальной копии графа выход `/Ceil_output_0`. Новая версия входного файла может отличаться. `gen.py` генерирует 580 последовательностей из слов (`words`) и специально составленных слогов. Это 27 минут синтетических примеров, не записи живой речи. `analyze.py` измеряет спектры, периодичность и частоты. `phones.py` группирует фонемы. `fit.py` чередует уточнение границ звуков и обучение двух полносвязных сетей. При повторном обучении случайность генерации может изменить результат.

## Источники

Идея миниатюрного синтезатора: [rockyfellr/small-tts](https://github.com/rockyfellr/small-tts). Код адаптирован из локального проекта small-tts-ru. Русские и английские веса не используются. Обучающие звуковые примеры получены с [hy_AM-gor-medium](https://huggingface.co/rhasspy/piper-voices/tree/main/hy/hy_AM/gor/medium). [Указанный в карточке источник](https://huggingface.co/davit312/piper-TTS-Armenian) отмечен GPL-2.0. Эта метка описывает источник, а не отдельную лицензию всего проекта. Исходная большая сеть в архив не входит. Перед публикацией проверьте условия для используемых материалов и выберите лицензию проекта.
