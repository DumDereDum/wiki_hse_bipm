Сверточные нейронные сети
=========================

**Convolutional Neural Networks (CNN)** — алгоритм глубоких нейронных сетей, который принимает изображение и может классифицировать объект на нем, выделяя ключевые признаки. Архитектура представляет собой несколько типов слоев, через которые последовательно преобразуются и обрабатываются двумерные данные.

Главным слоем является **сверточный**, который выполняет **свертку**. Этот процесс можно описать как **«скольжение» по входным данным**. Скользящее окно (**фильтр**) идет по полученным данным, создавая шаблон. По итогу создается **карта признаков**, за счет перемножения каждого шаблона на **ядро свертки** (сетка дискретных чисел или значений). Сама карта содержит значения для каждой позиции фильтра.

Нейронные сети в библиотеке Keras
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

1. **Первый шаг** — определить нейронную сеть  
2. **Компиляция сети**  
3. **Обучение**  
4. **Прогноз**

Оптимизаторы (optimizer)
^^^^^^^^^^^^^^^^^^^^^^^^

В процессе обучения необходимо **минимизировать функцию потерь** и **обновлять параметры (веса)** для повышения точности. Параметры нейронной сети — это обычно **веса связей**, которые изучаются на этапе обучения. Сам алгоритм (и входные данные) настраивает эти параметры.

**Оптимизатор** — это метод достижения лучших результатов, помощь в **ускорении обучения**. Это алгоритм, используемый для изменения параметров, таких как веса и скорость обучения, чтобы модель работала правильно и быстро.

Примеры оптимизаторов
^^^^^^^^^^^^^^^^^^^^^

- **SGD** (Stochastic Gradient Descent) — итерационный метод оптимизации целевой функции с подходящими свойствами гладкости (например, дифференцируемость). Можно рассматривать как стохастическую аппроксимацию метода градиентного спуска.
- **RMSprop** (Root Mean Squared Propagation) — адаптирует скорость обучения на основе величины градиентов для каждого параметра, вместо использования фиксированной скорости для всех.
- **Adam** (Adaptive Moment Estimation) — итеративный алгоритм оптимизации, используемый для минимизации функции потерь во время обучения нейронных сетей. Adam можно рассматривать как комбинацию RMSprop и стохастического градиентного спуска.

Определение нейронной сети для задачи многоклассовой классификации
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: python

    model = keras. Sequential([
        layers.Dense(64, activation="relu"),
        layers.Dense(64, activation="relu"),
        layers.Dense(46, activation="softmax")
    ])

    model.compile (optimizer="rmsprop",
        loss="categorical_crossentropy",
        metrics=["accuracy"])

    history = model.fit(partial_x_train,
        partial_y_train,
        epochs=20,
        batch_size=512,
        validation_data=(x_val, y_val))
    
    results = model.evaluate(x_test, y_test)
    predictions = model.predict(x_test)

База данных MNIST
^^^^^^^^^^^^^^^^^

База данных **MNIST** (Modified National Institute of Standards and Technology) — объёмная база данных образцов **рукописного написания цифр**.

- 60000 изображений для обучения  
- 10000 изображений для тестирования

.. code-block:: python

    (x_train, y_train_orig), (x_test, y_test_orig) = mnist.load_data()
    x_train shape: (60000, 28, 28, 1)
    # 60000 train samples
    # 10000 test samples

**Пример:**  
https://colab.research.google.com/drive/1PHt5LFsIG3vr8oyebfQ-Vmabo9AD0DnN?usp=sharing  
https://colab.research.google.com/drive/1tESt0W4D0K7owtY71zs3If6fv_AjB5i3?usp=sharing

Задача – классификация изображений природных явлений
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

- **Цель:** Распознать один из 4-х классов природных явлений:  
  - cloudy  
  - sunrise  
  - rain  
  - shine  

- **Цель:** Найти **показатели качества** для различных классификаторов

**Датасет доступен на Kaggle**:  
https://www.kaggle.com/datasets/pratik2901/multiclass-weather-dataset

**Объем датасета:**

- cloudy – 300 изображений  
- sunrise – 357  
- rain – 215  
- shine – 253  
- Всего: 1125 изображений

Этапы построения модели:
^^^^^^^^^^^^^^^^^^^^^^^^

**Шаг 1.** Используем модель **net_model.MobileNetV2**  
Каждому изображению соответствует **1280 признаков**, извлекаемых через:

.. code-block:: python

    X = []
    from tensorflow.keras. applications import mobilenet, mobilenet_v2
    categories = ['Sunrise', 'Shine', 'Rain', 'Cloudy']
    INPUT_SHAPE = 224
    net_model = mobilenet_v2
    net_model_class = net_model.MobileNetV2
    c = 0
    model = net_model_class(weights='imagenet', input_shape=(INPUT_SHAPE, INPUT_SHAPE, 3), include_top=False, pooling='avg')
    features_dict = {}
    for category in categories:
        category_dir = os.path.join(dir, category)
        category_fnames = [os.path.join(category_dir, fname) for fname in os.listdir(category_dir)][:]
        
        for img path in category fnames:
            C += 1
            img = image.load_img(img_path, target_size=(INPUT_SHAPE, INPUT_SHAPE))
            x = image.img_to_array(img)
            x = np.expand_dims(x, axis=0)
            x = net_model.preprocess_input(x)

            preds = model.predict(x)
            features_dict[str(os.path.basename(img_path) + "_" + str(c))] = preds X.append(np.array(preds))
            print('Predicted:', preds.shape, preds)
    
    print(c)

**Шаг 3.** Классы закодированы как метки: 0, 1, 2, 3

.. code-block:: python

    X1 = []
    Y = []
    for key, value in features_dict.items():
        label = 0
        if 'sunrise' in key:
            label = 1
        elif 'shine' in key:
            label = 2
        elif 'rain' in key:
            label = 3

        X1.append(value.flatten())
        Y.append(label)

**Шаг 4.** Разделение множества на **train** и **test**

.. code-block:: python

    from sklearn.model_selection import train_test_split
    from sklearn import metrics
    X_train, X_test, Y_train, Y_test = train_test_split(data_X, data_Y, test_size=0.2, random_state=2)

**Шаг 5.** Определение функции для подсчета **показателей качества**

.. code-block:: python

    def calc_metrics_cls(true, pred):
        stats = {
            'Accuracy': round(metrics.accuracy_score(true, pred),2),
            'F1': round(metrics.f1_score(true, pred, average='macro'),2)
        }
        print(f"Accuracy: {stats['Accuracy']}\nF1: {stats['F1']}")
        return stats
    cls_models_stats = {}

**Шаг 6.** Сравнение качества с использованием:

- **RandomForest**  
- **SGDClassifier**  
- **SVC**  
- **Neural Network Keras**

**Шаг 7.** Построение **таблицы результатов**

**Вывод:**  
Стандартные классификаторы и **нейронная сеть из библиотеки Keras** показывают **примерно одинаковые показатели качества**. Точность классификации для всех классификаторов **выше 90%**.