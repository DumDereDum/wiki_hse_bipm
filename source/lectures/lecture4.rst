
Лекция 4
--------

Express
~~~~~~~~

**Express** — минималистичный и гибкий веб-фреймворк для Node.js.  
Он предоставляет удобный API для работы с маршрутами, middleware и HTTP-запросами.

Зачем нужен Express?
~~~~~~~~~~~~~~~~~~~~

Стандартный модуль ``http`` в Node.js позволяет создать сервер, но работать с ним неудобно:

- Нет системы маршрутизации  
- Приходится вручную проверять ``req.url`` и ``req.method``  
- Нет встроенной обработки тела запросов (JSON, формы и т.п.)  
- Нет системы middleware  

Поэтому Express стал де-факто стандартом для веб-приложений на Node.js.

Факты об Express
~~~~~~~~~~~~~~~~~

- Первый релиз: **2010 год**  
- **4 версия** просуществовала более **10 лет**  
- **5 версия** вышла в 2024 году  
- Express — один из самых популярных пакетов в npm  
- Используется для REST API, SSR (через шаблонизаторы), микросервисов  


Пример сервера на ``http``
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: javascript

   const http = require('http');
   http.createServer((req, res) => {
       if (req.url === '/users' && req.method === 'GET') {
           res.writeHead(200, { 'Content-Type': 'application/json' });
           res.end(JSON.stringify([{ id: 1, name: 'User' }]));
       }
   }).listen(3000);


Пример сервера на Express
^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   npm init -y
   npm install express

В ``package.json``:

.. code-block:: json

   "type": "module"

Код:

.. code-block:: javascript

   import express from 'express';
   const app = express();

   app.get('/', (req, res) => {
       res.send('Hello World');
   });

   app.listen(3000, () => {
       console.log('Сервер запущен на http://localhost:3000');
   });


API Express
^^^^^^^^^^^

Основные методы объекта ``app``:

- ``listen(PORT, callback)`` — запуск сервера  
- ``METHOD(path, callback [, callback ...])`` — обработка маршрутов  
  - Примеры: ``app.get()``, ``app.post()``, ``app.put()``, ``app.delete()``  
- ``use([path,] callback [, callback...])`` — регистрация middleware  

Callback в маршрутах имеет сигнатуру:

.. code-block:: javascript

   (request, response, next) => { ... }


Middleware
^^^^^^^^^^

**Middleware** — это функции промежуточной обработки, которые могут:

- читать и изменять ``req`` и ``res``  
- завершить запрос (``res.send(...)``)  
- передать управление дальше через ``next()``  

Пример:

.. code-block:: javascript

   app.use((req, res, next) => {
       console.log('Запрос пришёл на:', req.path);
       next(); // обязательно, иначе цепочка прервётся
   });

Особенности:

- **Порядок подключения важен**  
- Если сначала ``app.use``, потом ``app.get`` → логирование сработает  
- Если наоборот → логирование не сработает для этого маршрута  


Типы middleware
^^^^^^^^^^^^^^^

Где они используются:

- логирование  
- парсинг тела запроса  
- авторизация и аутентификация  
- ограничение доступа  
- валидация данных  
- обработка ошибок  
- кастомная логика (например, загрузка пользователя из базы)  

Глобальные и локальные middleware
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Глобальные**:  

.. code-block:: javascript

   app.use(middleware);

- **Локальные**:  

.. code-block:: javascript

   app.post('/users', validateUserData, createUserCallback);


Обработка ошибок
^^^^^^^^^^^^^^^^

Специальный middleware с **4 аргументами**:  
``(error, request, response, next)``

Пример:

.. code-block:: javascript

   function errorHandler(err, req, res, next) {
       res.status(500).json({ error: err.message });
   }

   app.use(errorHandler);


Router
^^^^^^

**Router** — это мини-приложение Express для организации маршрутов.  
Помогает разделять код по модулям и упрощает масштабирование.

Пример роутера:

.. code-block:: javascript

   import { Router } from 'express';
   const router = Router();

   router.get('/', (req, res) => {
       res.send('Список пользователей');
   });

   router.post('/', (req, res) => {
       res.send('Создать пользователя');
   });

   export default router;

Подключение роутера:

.. code-block:: javascript

   import express from 'express';
   import userRoutes from './routes/userRoutes.js';

   const app = express();
   app.use(express.json());
   app.use('/users', userRoutes);

   app.listen(3000, () => console.log('Сервер запущен'));


Популярные пакеты
^^^^^^^^^^^^^^^^^

- ``body-parser`` — парсинг ``json`` и ``urlencoded`` данных (раньше был встроен в Express)  
- ``dotenv`` — работа с конфигурацией через ``.env``  
- ``nodemon`` — автоматический перезапуск при изменениях  
- ``mongoose`` (MongoDB), ``sequelize`` (SQL), ``knex`` (query builder), ``pg`` (PostgreSQL)  

Пример использования ``body-parser``:

.. code-block:: javascript

   import express from 'express';
   import bodyParser from 'body-parser';

   const app = express();
   app.use(bodyParser.json());
   app.use(bodyParser.urlencoded({ extended: true }));

Работа с переменными окружения (dotenv)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. note::
   Использование переменных окружения позволяет не хранить секреты (пароли, ключи) прямо в коде, 
   а брать их из внешнего окружения (например, из Docker, CI/CD или `.env` файла).  
   Это безопаснее и удобнее для масштабирования.

Пример ``.env`` файла:

.. code-block:: bash

    PORT=4000
    DB_HOST=localhost
    DB_USER=admin
    DB_PASSWORD=12345

Подключение в проекте:

.. code-block:: javascript

    import 'dotenv/config';
    console.log(process.env.PORT);

Таким образом, при запуске приложения можно использовать значения из файла ``.env``.


Nodemon
^^^^^^^

Раньше для автоматического перезапуска приложения при изменениях использовали пакет **nodemon**.  
Теперь в Node.js можно запускать с флагом ``--watch``:

.. code-block:: bash

    node --watch ./index.js


Подключение баз данных
^^^^^^^^^^^^^^^^^^^^^^^

Express-приложение может работать с разными СУБД: **MongoDB**, **PostgreSQL**, **Redis** и др.

Mongoose (MongoDB ODM)
~~~~~~~~~~~~~~~~~~~~~~

Подключение базы данных:

.. code-block:: javascript

    import 'dotenv/config';
    import express from 'express';
    import mongoose from 'mongoose';

    const app = express();
    const PORT = process.env.PORT || 3000;
    const MONGO_URI = process.env.MONGO_URI || 'mongodb://localhost:27017/mydb';

    try {
        await mongoose.connect(MONGO_URI);
        console.log('MongoDB подключен');

        app.listen(PORT, () => {
            console.log(`Сервер запущен на http://localhost:${PORT}`);
        });
    } catch (err) {
        console.error('Ошибка подключения к MongoDB:', err);
        process.exit(1);
    }


Модель и схема пользователя
~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Схема (Schema)** — описание структуры документа:  
- поля  
- типы  
- ограничения  
- значения по умолчанию  
- правила валидации  

**Модель (Model)** — фабрика для работы с коллекцией в MongoDB (например, ``users``).

Пример схемы и модели:

.. code-block:: javascript

    import mongoose from 'mongoose';

    const userSchema = new mongoose.Schema({
        login: {
            type: String,
            required: true,
            unique: true
        },
        password: {
            type: String,
            required: true
        }
    }, { timestamps: true });

    export const User = mongoose.model('User', userSchema);


CRUD-операции (на примере пользователя)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Создание пользователя:

.. code-block:: javascript

    app.post('/users', async (req, res) => {
        try {
            const user = await User.create(req.body);
            res.status(201).json(user);
        } catch (err) {
            res.status(400).json({ error: err.message });
        }
    });

Чтение пользователя:

.. code-block:: javascript

    app.get('/users/:login', async (req, res) => {
        try {
            const user = await User.findOne({ login: req.params.login });

            if (!user) {
                return res.status(404).json({ message: 'Пользователь не найден' });
            }

            res.json({
                id: user._id,
                login: user.login,
                createdAt: user.createdAt,
            });
        } catch (err) {
            res.status(500).json({ error: 'Ошибка при поиске пользователя' });
        }
    });


Валидация данных
^^^^^^^^^^^^^^^^

.. note::
   Валидация нужна для проверки корректности данных и их приведения к нужному типу.

Популярные библиотеки:
- **zod**
- **yup**
- **joi**

Пример схемы валидации (zod):

.. code-block:: javascript

    import { z } from 'zod';

    export const userSchema = z.object({
        name: z.string().min(1),
        email: z.string().email(),
        age: z.number().int().positive(),
    });


Фабрика middleware для валидации
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Можно написать универсальное middleware, которое проверяет тело запроса через схему:

.. code-block:: javascript

    export const validate = (schema) => (req, res, next) => {
        const result = schema.safeParse(req.body);

        if (!result.success) {
            return res.status(400).json({ errors: result.error.errors });
        }

        req.body = result.data;
        next();
    };

Использование в роутере:

.. code-block:: javascript

    import { Router } from 'express';
    import { validate } from './validate.js';
    import { userSchema } from './schemas/userSchema.js';

    const router = Router();

    router.post('/', validate(userSchema), (req, res) => {
        res.send(`Создан пользователь: ${req.body.name}`);
    });

    export default router;


Таблица: Основные элементы работы с Express и MongoDB
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

+-------------------------+---------------------------------------------------+
| Элемент                 | Назначение                                        |
+=========================+===================================================+
| ``dotenv``              | Подгрузка переменных окружения из ``.env`` файла  |
+-------------------------+---------------------------------------------------+
| ``nodemon`` / ``watch`` | Автоперезапуск приложения при изменении файлов    |
+-------------------------+---------------------------------------------------+
| ``mongoose.Schema``     | Описание структуры документа                      |
+-------------------------+---------------------------------------------------+
| ``mongoose.Model``      | Работа с коллекцией (CRUD)                        |
+-------------------------+---------------------------------------------------+
| ``User.create``         | Создание документа                                |
+-------------------------+---------------------------------------------------+
| ``User.findOne``        | Поиск одного документа                            |
+-------------------------+---------------------------------------------------+
| ``zod`` / ``yup``       | Валидация данных                                  |
+-------------------------+---------------------------------------------------+
| Middleware ``validate`` | Проверка данных перед вызовом обработчика         |
+-------------------------+---------------------------------------------------+

TypeScript и Express
~~~~~~~~~~~~~~~~~~~~

Старт проекта
^^^^^^^^^^^^^

.. code-block:: bash

   npm init -y
   npm install express
   npm install -D typescript ts-node @types/node @types/express

   npx tsc --init

Простой сервер на TypeScript + Express
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: typescript

   import express, { Request, Response } from 'express';

   const app = express();
   app.use(express.json());

   app.get('/', (req: Request, res: Response) => {
       res.send('Hello from TypeScript + Express!');
   });

   app.listen(3000, () => {
       console.log('Server running at http://localhost:3000');
   });

Настройка ``tsconfig.json``
^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: json

   {
     "compilerOptions": {
       "target": "ES2020",
       "module": "CommonJS",
       "moduleResolution": "Node",
       "strict": true,
       "esModuleInterop": true,
       "skipLibCheck": true,
       "outDir": "dist"
     },
     "include": ["src"]
   }

Скрипты ``package.json``
^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: json

   "scripts": {
     "dev": "ts-node src/index.ts",
     "build": "tsc",
     "start": "node dist/index.js"
   }

Nodemon (автоматический рестарт)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. code-block:: bash

   npm install -D nodemon

.. code-block:: json

   {
     "watch": ["src"],
     "ext": "ts",
     "ignore": ["dist"],
     "exec": "ts-node ./src/index.ts"
   }

.. code-block:: json

   "scripts": {
     "dev": "nodemon",
     "build": "tsc",
     "start": "node dist/index.js"
   }

Валидация с Zod
~~~~~~~~~~~~~~~

**Пример схемы пользователя:**

.. code-block:: typescript

   import { z } from 'zod';

   export const userSchema = z.object({
     name: z.string().min(1),
     email: z.string().email(),
     age: z.number().int().positive(),
   });

   export type UserInput = z.infer<typeof userSchema>;

**Мидлвар для валидации:**

.. code-block:: typescript

   import { Request, Response, NextFunction } from 'express';
   import { ZodSchema, z } from 'zod';

   export const validate =
   <T extends ZodSchema>(schema: T) =>
     (req: Request<unknown, unknown, z.infer<T>>, res: Response, next: NextFunction) => {
       const result = schema.safeParse(req.body);

       if (!result.success) {
         res.status(400).json({ errors: result.error.errors });
         return;
       }

       req.body = result.data;
       next();
     };

**Использование роутера:**

.. code-block:: typescript

   import { Router, Request, Response } from 'express';
   import { userSchema, UserInput } from '../schemas/userSchema';
   import { validate } from '../middlewares/validate';

   const router = Router();

   router.post(
     '/',
     validate(userSchema),
     (req, res) => {
       const { name, email, age } = req.body;
       res.send(`Пользователь ${name}, ${email}, ${age}`);
     }
   );

   export default router;

State Management
~~~~~~~~~~~~~~~~

Что такое состояние (state)
~~~~~~~~~~~~~~~~~~~~~~~~~~~

``State`` — это данные, которые определяют, как приложение выглядит и работает в текущий момент.

**Цели управления состоянием:**

- централизованное управление состоянием;
- отслеживание изменений;
- упрощение обмена данными между компонентами.

Популярные менеджеры состояния
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

+----------+--------------------------+
| Менеджер | Особенности              |
+==========+==========================+
| Redux    | Строгая структура,       |
|          | экосистема инструментов  |
+----------+--------------------------+
| Zustand  | Лёгкий, без бойлерплейта |
+----------+--------------------------+
| MobX     | Реактивность             |
+----------+--------------------------+
| Jotai    | Работа с атомами,        |
|          | простота                 |
+----------+--------------------------+

Redux
~~~~~

Основные понятия
^^^^^^^^^^^^^^^^^

+------------+------------------------------------------------+
| Термин     | Описание                                       |
+============+================================================+
| state      | Текущее состояние приложения                   |
+------------+------------------------------------------------+
| action     | Объект, описывающий изменение                  |
+------------+------------------------------------------------+
| dispatch   | Функция, отправляющая action                   |
+------------+------------------------------------------------+
| reducer    | Функция, создающая новое состояние             |
+------------+------------------------------------------------+
| selector   | Функция для извлечения нужных данных из state  |
+------------+------------------------------------------------+

**Пример state:**

.. code-block:: json

   {
     "user": { "name": "Nikita", "loggedIn": true },
     "cart": [],
     "theme": "dark"
   }

**Action:**

.. code-block:: json

   { "type": "INCREMENT" }
   { "type": "ADD_TODO", "payload": "Купить хлеб" }

**Reducer:**

.. code-block:: typescript

   function counterReducer(state = 0, action: any) {
     switch (action.type) {
       case 'INCREMENT':
         return state + 1;
       case 'DECREMENT':
         return state - 1;
       default:
         return state;
     }
   }

**Selector:**

.. code-block:: typescript

   const selectUserName = (state: any) => state.user.name;

Использование Redux в React
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   npm install @reduxjs/toolkit react-redux

**Slice:**

.. code-block:: typescript

   import { createSlice } from '@reduxjs/toolkit';

   const counterSlice = createSlice({
     name: 'counter',
     initialState: { value: 0 },
     reducers: {
       increment: (state) => { state.value++ },
       decrement: (state) => { state.value-- },
       addBy: (state, action) => { state.value += action.payload },
     }
   });

   export const { increment, decrement, addBy } = counterSlice.actions;
   export default counterSlice.reducer;

**Store:**

.. code-block:: typescript

   import { configureStore } from '@reduxjs/toolkit';
   import counterReducer from '../features/counter/counterSlice';

   export const store = configureStore({
     reducer: {
       counter: counterReducer,
     },
   });

   export type RootState = ReturnType<typeof store.getState>;
   export type AppDispatch = typeof store.dispatch;

**Provider:**

.. code-block:: typescript

   import React from 'react';
   import ReactDOM from 'react-dom/client';
   import App from './App';
   import { Provider } from 'react-redux';
   import { store } from './app/store';

   ReactDOM.createRoot(document.getElementById('root')!).render(
     <React.StrictMode>
       <Provider store={store}>
         <App />
       </Provider>
     </React.StrictMode>
   );

**Компонент Counter:**

.. code-block:: typescript

   import { useSelector, useDispatch } from 'react-redux';
   import { increment, decrement, addBy } from './features/counter/counterSlice';
   import type { RootState, AppDispatch } from './app/store';

   export function Counter() {
     const value = useSelector((state: RootState) => state.counter.value);
     const dispatch = useDispatch<AppDispatch>();

     return (
       <div>
         <h1>{value}</h1>
         <button onClick={() => dispatch(increment())}>+1</button>
         <button onClick={() => dispatch(decrement())}>-1</button>
         <button onClick={() => dispatch(addBy(5))}>+5</button>
       </div>
     );
   }

**Селекторы:**

.. code-block:: typescript

   import { createSelector } from '@reduxjs/toolkit';
   import { RootState } from '../../app/store';

   const selectCounter = (state: RootState) => state.counter;

   export const selectCounterValue = createSelector(
     [selectCounter],
     (counter) => counter.value
   );

   export const selectIsEven = createSelector(
     [selectCounterValue],
     (value) => value % 2 === 0
   );

**DevTools:**

- Устанавливаем расширение для браузера  
- Включаем при ``configureStore``


Next.js
~~~~~~~

Установка
^^^^^^^^^

.. code-block:: bash

   npx create-next-app@latest


Почему не просто React?
~~~~~~~~~~~~~~~~~~~~~~~~

- React — это библиотека отображения.
- Нет встроенного роутинга.
- Нет механизмов загрузки данных.
- Нет поддержки SEO.


App Router
~~~~~~~~~~

Раньше использовался **Page Router**, ему на смену пришёл **App Router**.  
Для новых проектов рекомендуется использовать именно его.


Структура проекта
~~~~~~~~~~~~~~~~~

.. code-block:: text

   /app
     layout.tsx
     page.tsx
     about/
       page.tsx
     dashboard/
       layout.tsx
       page.tsx
       loading.tsx
       error.tsx


Типы файлов
~~~~~~~~~~~

Эти механизмы встроены и не требуют дополнительных библиотек.

- ``layout``  
- ``page``  
- ``loading``  
- ``error``  
- ``not-found``  


Layout
~~~~~~

Компонент, который оборачивает дочерние маршруты и сохраняется при навигации.

Используется для:

- навигации  
- шапки и подвала  
- общих стилей или провайдеров  


Page
~~~~

Каждый ``page.tsx`` становится отдельной страницей, доступной по URL.

**Примеры:**

- ``about/page.tsx`` → ``/about``  
- ``blog/page.tsx`` → ``/blog``  


Вложенная структура
~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   /app
     dashboard/
       layout.tsx       → /dashboard/*
       page.tsx         → /dashboard
       analytics/page.tsx → /dashboard/analytics


Loading
~~~~~~~~~~

Используется при асинхронной загрузке данных.


Error
~~~~~

Перехватывает ошибки в дереве под собой.


Not-found
~~~~~~~~~

Обрабатывает ошибку 404.


Клиентские и серверные компоненты
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Серверные компоненты** (по умолчанию):

- поддерживают ``async/await``  
- имеют доступ к серверным функциям (БД, API)  
- возвращают готовый HTML на клиент  
- не могут использовать React-хуки (``useState``, ``useEffect``)  

.. code-block:: jsx

   export default async function ProductsPage() {
     const products = await fetch('https://api.com/products').then(r => r.json());
     return (
       <div>
         {products.map(p => <ProductCard key={p.id} {...p} />)}
       </div>
     );
   }

Код не попадает в JS-бандл и не выполняется в браузере.


**Клиентские компоненты**  
Для их обозначения используется директива:

.. code-block:: jsx

   "use client"

Пример:

.. code-block:: jsx

   import { useState } from 'react';

   export default function Counter() {
     const [count, setCount] = useState(0);
     return <button onClick={() => setCount(count + 1)}>{count}</button>;
   }

Особенности:

- попадают в JS-бандл и выполняются в браузере  
- можно использовать все React-хуки  
- ``async/await`` — только внутри ``useEffect``  


Вложенность и композиция
~~~~~~~~~~~~~~~~~~~~~~~~~

- Клиентские компоненты можно вкладывать внутрь серверных.  
- Обратное — невозможно.  

Пример композиции:

.. code-block:: jsx

   import Counter from './Counter'; // клиентский

   export default function Page() {
     return (
       <div>
         <h1>Главная</h1>
         <Counter />
       </div>
     );
   }


Навигация
~~~~~~~~~

Для переходов используется ``<Link />``.

Особенности:

- работает как SPA: переход без перезагрузки  
- данные передаются в спец. формате  
- ``Layout`` выше по дереву не перерендериваются  


Рендеринг
~~~~~~~~~~

Типы рендеринга:

- **SSR** — Server-Side Rendering  
- **SSG** — Static Site Generation  
- **ISR** — Incremental Static Regeneration  
- **CSR** — Client-Side Rendering  


SSR — Server-Side Rendering
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: jsx

   export default async function Page() {
     const res = await fetch('https://api.com/data');
     const data = await res.json();
     return <div>{data.title}</div>;
   }

HTML генерируется на сервере при каждом запросе.  

Подходит для:

- динамического, часто обновляющегося контента  
- страниц с авторизацией и сессиями  


SSG — Static Site Generation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

HTML генерируется на этапе сборки (``next build``).  

Подходит для:

- редкого обновления контента (блоги, документация)  
- SEO и скорости  

Пример кэширования:

.. code-block:: js

   await fetch(..., { cache: 'force-cache' });


ISR — Incremental Static Regeneration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

HTML кэшируется и отдаётся как при SSG, но Next.js пересоздаёт его в фоне.

.. code-block:: jsx

   export const revalidate = 60; // каждые 60 сек

   export default async function Page() {
     const res = await fetch('https://api.com/news');
     const data = await res.json();
     return <div>{data.title}</div>;
   }

Подходит для:

- новостных лент  
- прайс-листов  
- каталогов  


CSR — Client-Side Rendering
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: jsx

   'use client'
   import { useEffect, useState } from 'react';

   export default function ClientComponent() {
     const [data, setData] = useState(null);

     useEffect(() => {
       fetch('/api/data')
         .then(r => r.json())
         .then(setData);
     }, []);

     return <div>{data?.title}</div>;
   }

HTML сначала пустой или с заглушкой → данные загружаются на клиенте.  

Подходит для:

- данных, не влияющих на SEO  
- интерактивных UI-компонентов  


Роутинг
~~~~~~~

**Пример структуры:**

.. code-block:: text

   /app
     page.tsx
     about/page.tsx      → /about
     products/page.tsx   → /products

Роутинг работает автоматически, ``react-router`` не нужен.


Динамические маршруты
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   /app/products/[id]/page.tsx → /products/123

Пример:

.. code-block:: tsx

   type Props = {
     params: Promise<{ id: string }>;
   };

   export default async function ProductPage({ params }: Props) {
     const { id } = await params;
     return <h1>Продукт: {id}</h1>;
   }


Генерация путей
~~~~~~~~~~~~~~~

.. code-block:: js

   export async function generateStaticParams() {
     const res = await fetch('https://api.com/products');
     const products = await res.json();
     return products.map(p => ({ id: p.id.toString() }));
   }

Используется при ``next build`` для генерации HTML.


SEO

Мета-данные задаются через ``metadata``.

.. code-block:: js

   export const metadata = {
     title: 'Название страницы',
     description: 'Описание для SEO',
     openGraph: {
       title: 'OG title',
       description: 'OG description',
       url: 'https://example.com',
       images: [
         {
           url: 'https://example.com/og-image.jpg',
           width: 1200,
           height: 630,
         },
       ],
     },
     twitter: {
       card: 'summary_large_image',
       title: 'Twitter title',
       description: 'Twitter desc',
       images: ['https://example.com/twitter.jpg'],
     }
   };

**Динамическая мета:**

.. code-block:: js

   export async function generateMetadata({ params }) {
     const product = await fetch(`https://api.com/products/${params.id}`)
       .then(r => r.json());

     return {
       title: product.name,
       description: product.description,
       openGraph: {
         images: [product.image],
       },
     };
   }


Вывод
~~~~~

Next.js с App Router — это современный фреймворк для React, где сервер, маршруты, данные и SEO работают "из коробки".
