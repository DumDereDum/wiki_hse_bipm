Линейная регрессия и сравнение моделей
======================================

Задание: Предсказание цены мотоцикла по характеристикам
-------------------------------------------------------

В этом задании предстоит построить различные модели линейной регрессии для задачи предсказания стоимости мотоцикла по его характеристикам.

**Данные:**

Используйте файл `moto_price_data <https://drive.google.com/file/d/1atg1lOyw08CSDK4kgdZ0Ke-rjw2O3Tje/view?usp=sharing>`_, содержащий сведения о мотоциклах (характеристики и цены).

**Алгоритм выполнения:**

1. Проведите загрузку и предварительный анализ данных (проверьте формат, пропуски, выбросы).
2. Примените шкалирование признаков (например, StandardScaler или MinMaxScaler из sklearn).
3. Постройте модели линейной регрессии:

   - Обычная МНК (LinearRegression)
   - Lasso-регрессия
   - Ridge-регрессия
   - LAMA (LightAutoML)

4. Для каждой модели:

   - Обучите модель на тренировочных данных.
   - Получите предсказания на тестовой (или валидационной) выборке.
   - Оцените качество с помощью метрик (например, R², MAE, RMSE).
   - Сравните полученные результаты между моделями.

**Пример кода для шкалирования и обучения моделей:**

.. code-block:: python

    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LinearRegression, Lasso, Ridge
    from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
    from lightautoml.automl.presets.tabular_presets import TabularAutoML

    # Разделение данных
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Стандартизация данных
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Обычная линейная регрессия
    lr = LinearRegression()
    lr.fit(X_train_scaled, y_train)
    y_pred_lr = lr.predict(X_test_scaled)

    # Lasso
    lasso = Lasso()
    lasso.fit(X_train_scaled, y_train)
    y_pred_lasso = lasso.predict(X_test_scaled)

    # Ridge
    ridge = Ridge()
    ridge.fit(X_train_scaled, y_train)
    y_pred_ridge = ridge.predict(X_test_scaled)

    # LAMA (LightAutoML)
    automl = TabularAutoML()
    oof_pred = automl.fit_predict(X_train, y_train)
    test_pred = automl.predict(X_test)

    # Оценка качества
    print("Linear Regression R2:", r2_score(y_test, y_pred_lr))
    print("Lasso R2:", r2_score(y_test, y_pred_lasso))
    print("Ridge R2:", r2_score(y_test, y_pred_ridge))
    print("LAMA R2:", r2_score(y_test, test_pred.data[:, 0]))