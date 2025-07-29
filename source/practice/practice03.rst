Линейная регрессия, регуляризация, подбор параметров
====================================================

Задача 1. Линейная регрессия с несколькими переменными
------------------------------------------------------

В этой части предстоит реализовать линейную регрессию с несколькими переменными для предсказания цены жилья.

Пример: если вы хотите продать дом, одну из стратегий оценки его рыночной стоимости можно построить на анализе данных о недавно проданных объектах и обучении модели предсказания цен.

**Данные:**

В файле `ex1data2.txt <https://drive.google.com/file/d/1Nd2uCS0NmN3K-Y74GBSJEbZp4AynJAjz/view?usp=sharing>`_ содержится обучающая выборка по ценам на жильё в Портленде, штат Орегон.

- Первая колонка — площадь дома (кв. футы)
- Вторая колонка — число спален
- Третья колонка — цена дома

**Рекомендация:**

Перед обучением рекомендуется провести базовую предобработку данных: проверить на пропуски, при необходимости отнормировать параметры.


Задача 2. Реализация и сравнение моделей
----------------------------------------

1. Решите задачу предсказания цены стандартными регрессионными моделями из sklearn.

2. Реализуйте метод наименьших квадратов (МНК) — сначала для одномерного случая, затем для полиномиальной регрессии (можно использовать PolynomialFeatures из sklearn).

3. Для моделей из пунктов 1 и 2 добавьте регуляризацию (например, Lasso, Ridge).
   Подберите параметр регуляризации с помощью перебора (GridSearch).
   Сравните результаты (качество, оптимальные параметры) и сделайте выводы.

**Пояснения:**

- Регуляризация помогает избежать переобучения и контролировать сложность модели.
- Для подбора параметров, таких как коэффициент регуляризации (alpha), удобно использовать GridSearchCV из sklearn.

**Пример использования GridSearchCV для подбора alpha:**

.. code-block:: python

    from sklearn.model_selection import GridSearchCV
    from sklearn.linear_model import Lasso
    import numpy as np

    alpha_range = np.arange(0, 10, 0.1)
    model = Lasso(random_state=0)

    param = {'alpha': alpha_range}

    # Подбор по метрике R2
    grid_search_r2 = GridSearchCV(model, param_grid=param)
    grid_search_r2.fit(X_train, y_train)

    # Подбор по MAE
    grid_search_MAE = GridSearchCV(model, param_grid=param, scoring='neg_mean_absolute_error')
    grid_search_MAE.fit(X_train, y_train)

    # Подбор по RMSE
    grid_search_RMSE = GridSearchCV(model, param_grid=param, scoring='neg_root_mean_squared_error')
    grid_search_RMSE.fit(X_train, y_train)

    # Вывод результатов
    print('Scoring R2')
    print('Best R2 score:', grid_search_r2.best_score_)
    print('Best parameters:', grid_search_r2.best_params_)
    print()

    print('Scoring MAE')
    print('Best MAE score:', abs(grid_search_MAE.best_score_))
    print('Best parameters:', grid_search_MAE.best_params_)

    print('Scoring RMSE')
    print('Best RMSE score:', abs(grid_search_RMSE.best_score_))
    print('Best parameters:', grid_search_RMSE.best_params_)