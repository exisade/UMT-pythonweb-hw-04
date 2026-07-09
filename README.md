# UMT-pythonweb-hw-04

Асинхронне сортування файлів за розширеннями.

## Запуск

```bash
python main.py source_folder output_folder
```

### Приклад

```bash
python main.py ./source ./output
```

Після виконання у папці `output` буде створено структуру:

```
output/
│
├── jpg/
├── png/
├── pdf/
├── txt/
├── zip/
└── no_extension/
```

Файли копіюються, а не переміщуються.

Помилки записуються у `errors.log`.