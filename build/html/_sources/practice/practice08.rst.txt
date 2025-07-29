Классификация изображений с использованием нейронных сетей
===========================================================================================

Задание 1. Определение наличия опухоли на МРТ-снимках
------------------------------------------------------
**Цель:**

Построить модель, которая определяет, присутствует ли опухоль на МРТ-снимке.

**Датасеты:**

- `Снимки с опухолью (Yes) <https://drive.google.com/drive/folders/1_3eo5ITOZbIGkTs-DUjXl2oyw4nHcEM5?usp=sharing>`_
- `Снимки без опухоли (No) <https://drive.google.com/drive/folders/1dRKdXCjIeUl1n2ehNqT56jh_H-7g_GJ_?usp=sharing>`_

**Рекомендация:**

Для извлечения признаков (фич) из изображений можно использовать предобученную нейронную сеть (например, MobileNetV2).

`Пример извлечения признаков <https://colab.research.google.com/drive/1PGTAuHO1SJcsyeY3y8XBD8uOCXOCFPZN?usp=sharing>`_

**Этапы выполнения:**

1. Загрузить и подготовить изображения.
2. Извлечь признаки с помощью сверточной нейронной сети (например, MobileNetV2).
3. Построить классификатор (например, LogisticRegression, SVC, RandomForest).
4. Оценить качество модели (Accuracy, ROC AUC, F1-score).


Задание 2. Бинарная классификация: определение cat/dog
------------------------------------------------------
**Цель:**

Реализовать модель бинарной классификации для определения, изображён ли на картинке кот или собака.

**Датасет:**

`Скачать датасет <https://drive.google.com/drive/folders/1Xzzr_avjv-PutDlodgTS7fyMtThuYBF1?usp=sharing>`_

**Требования:**

- Для извлечения признаков использовать MobileNetV2.
- Найти не менее 3-х показателей качества (например, Accuracy, ROC AUC, F1-score).
- Добиться Accuracy не менее 70%.

**Рекомендации:**

- Перед использованием MobileNetV2 убедитесь, что изображения приведены к требуемому размеру и формату.
- Применяйте масштабирование или нормализацию данных, если это требуется для выбранных классификаторов.
- Для повышения качества можно использовать data augmentation.
- Для сравнения моделей можно использовать различные классификаторы (LogisticRegression, RandomForest, SVC и др.).

**Пример работы с MobileNetV2 для извлечения фич:**

.. code-block:: python

    from tensorflow.keras.applications import MobileNetV2
    from tensorflow.keras.preprocessing import image
    from tensorflow.keras.applications.mobilenet_v2 import preprocess_input
    import numpy as np

    model = MobileNetV2(weights='imagenet', include_top=False, pooling='avg')

    img_path = 'example.jpg'
    img = image.load_img(img_path, target_size=(224, 224))
    x = image.img_to_array(img)
    x = np.expand_dims(x, axis=0)
    x = preprocess_input(x)
    features = model.predict(x)