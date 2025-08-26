Лекция 3
--------

Пре- и постпроцессоры. Разделение кода на компоненты. React
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Пре- и постпроцессоры
~~~~~~~~~~~~~~~~~~~~~

При разработке веб-приложений программисты используют дополнительные инструменты, которые упрощают работу с кодом.  
Все они делятся на **препроцессоры** и **постпроцессоры**.

**Препроцессоры**

- Работают *до компиляции* и расширяют язык разметки или стилей.  
- Позволяют использовать: переменные, функции, вложенность, миксины.  
- Код, написанный на препроцессоре, преобразуется в обычный CSS или HTML, который понимает браузер.  

Примеры: **Sass/SCSS, Less, Stylus**.

.. code-block:: scss

   $main-color: #3498db;

   body {
      background: $main-color;

      h1 {
         color: white;
      }
   }

После компиляции:

.. code-block:: css

   body {
      background: #3498db;
   }

   body h1 {
      color: white;
   }

**Постпроцессоры**

- Работают *после компиляции*, уже с готовым CSS-кодом.  
- Их задача — автоматическая оптимизация и совместимость.  

Основные функции постпроцессоров:

- добавление **вендорных префиксов** (для старых браузеров);  
- минификация (уменьшение объёма кода);  
- анализ и проверка ошибок.  

Пример (PostCSS + autoprefixer):

Исходный код:

.. code-block:: css

   .flex {
      display: flex;
   }

После постпроцессора:

.. code-block:: css

   .flex {
      display: -webkit-box;
      display: -ms-flexbox;
      display: flex;
   }


Шаблонизаторы HTML
~~~~~~~~~~~~~~~~~~

**Шаблонизаторы** — это инструменты для динамической генерации HTML.  
Они позволяют подставлять данные в заранее подготовленный шаблон.

Используются для:

- рендеринга на стороне сервера;  
- генерации статических сайтов;  
- упрощения фронтенд-сборки.  

**Пример работы:**

Вместо того чтобы вручную писать:

.. code-block:: html

   <p>Привет, Timothy!</p>
   <p>Привет, Forbes!</p>

Можно создать **шаблон**, где имя будет подставляться автоматически.


Pug
~~~

**Pug** — это шаблонизатор с минималистичным синтаксисом, где структура задаётся через отступы.

template.pug:

.. code-block:: pug

   p #{name}'s Pug source code!

Node.js-код:

.. code-block:: javascript

   const pug = require('pug');

   // Компиляция шаблона
   const compiledFunction = pug.compileFile('template.pug');

   console.log(compiledFunction({ name: 'Timothy' }));
   // "<p>Timothy's Pug source code!</p>"

   console.log(compiledFunction({ name: 'Forbes' }));
   // "<p>Forbes's Pug source code!</p>"


Handlebars / Mustache
~~~~~~~~~~~~~~~~~~~~~

**Handlebars** и **Mustache** — популярные шаблонизаторы, которые сохраняют привычный HTML-синтаксис, но позволяют вставлять данные внутрь.

Подключение и пример:

.. code-block:: html

   <script src="https://cdn.jsdelivr.net/npm/handlebars@latest/dist/handlebars.js"></script>

   <script>
      // Компиляция шаблона
      var template = Handlebars.compile("Handlebars <b>{{doesWhat}}</b>");

      // Выполнение с данными
      console.log(template({ doesWhat: "rocks!" }));
      // "Handlebars <b>rocks!</b>"
   </script>


Работа с вложенными объектами
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Шаблоны могут работать не только с простыми переменными, но и с вложенными объектами и массивами.

**Пример входных данных:**

.. code-block:: javascript

   {
      person: {
         firstname: "Yehuda",
         lastname: "Katz"
      }
   }

**Шаблон:**

.. code-block:: handlebars

   {{person.firstname}} {{person.lastname}}

**Результат:**

.. code-block:: html

   Yehuda Katz

**Работа с контекстом с помощью `with`**

В Handlebars можно "погружаться" внутрь объекта, чтобы не писать длинные цепочки через точку.  
Для этого используется блок-хелпер ``with``.

Пример:

.. code-block:: handlebars

   {{#with person}}
     {{firstname}} {{lastname}}
   {{/with}}

Входные данные (контекст):

.. code-block:: json

   {
     "person": {
       "firstname": "Yehuda",
       "lastname": "Katz"
     }
   }

Результат:

.. code-block:: html

   Yehuda Katz


**Итерация массивов: хелпер `each`**

Хелпер ``each`` позволяет перебрать массив и отрендерить каждый элемент с помощью простых выражений Handlebars.

Пример:

.. code-block:: handlebars

   <ul class="people_list">
     {{#each people}}
       <li>{{this}}</li>
     {{/each}}
   </ul>

Входные данные:

.. code-block:: json

   {
     "people": [
       "Yehuda Katz",
       "Alan Johnson",
       "Charles Jolley"
     ]
   }

Результат:

.. code-block:: html

   <ul class="people_list">
     <li>Yehuda Katz</li>
     <li>Alan Johnson</li>
     <li>Charles Jolley</li>
   </ul>


EJS (Embedded JavaScript Templates)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

EJS — ещё один популярный шаблонизатор, синтаксис которого максимально похож на обычный JavaScript.  
Вместо фигурных скобок здесь используются конструкции вида ``<% %>``.

**Пример 1: простая вставка**

.. code-block:: javascript

   let ejs = require('ejs');
   let people = ['geddy', 'neil', 'alex'];

   let html = ejs.render('<%= people.join(", "); %>', { people: people });

Результат:

.. code-block:: html

   geddy, neil, alex


**Пример 2: цикл + include**

EJS позволяет использовать циклы и подключать другие шаблоны (include).

.. code-block:: ejs

   <ul>
     <% users.forEach(function(user){ %>
       <%- include('user/show', { user: user }); %>
     <% }); %>
   </ul>


Препроцессоры CSS
~~~~~~~~~~~~~~~~~

**Зачем были нужны?**

Препроцессоры появились как ответ на ограничения CSS:

* Делали CSS более похожим на язык программирования.
* Повышали читаемость и удобство написания.
* Давали возможность переиспользовать код.
* Поддерживали модульность.

**Что они добавляли?**

* **Переменные** (для цветов, размеров, шрифтов).
* **Вложенность** селекторов.
* **Условия, циклы, импорты**.
* **Миксины** и **функции**.
* **Модульность** через импорт отдельных файлов.

**Основные препроцессоры:**

* Sass/SCSS  
* Less  
* Stylus  


**SCSS (пример)**

.. code-block:: scss

   $font-stack: Helvetica, sans-serif;
   $primary-color: #333;

   body {
     font: 100% $font-stack;
     color: $primary-color;
   }


**Sass (отступы вместо фигурных скобок)**

.. code-block:: sass

   $font-stack: Helvetica, sans-serif
   $primary-color: #333

   body
     font: 100% $font-stack
     color: $primary-color


**Less (пример)**

.. code-block:: less

   @some: foo;

   div {
     margin: if((2 > 1), 0, 3px);
     color: if((iscolor(@some)), @some, black);
   }


**Сложный пример SCSS**

.. code-block:: scss

   @use "sass:list";
   @use "sass:color";

   $font-stack: Helvetica, Arial;
   $primary-color: #333;

   body {
     $font-stack: list.append($font-stack, sans-serif);
     font: $font-stack;
   }

   a {
     color: $primary-color;

     &:hover {
       color: color.scale($primary-color, $lightness: 20%);
     }
   }


Tailwind CSS
~~~~~~~~~~~~

Tailwind — современный CSS-фреймворк, который работает по принципу **utility-first** (утилитарные классы).  
Вместо написания отдельных стилей разработчик применяет готовые классы прямо в HTML.

**Пример:**

.. code-block:: html

   <div class="flex flex-col items-center gap-6 p-7 md:flex-row md:gap-8 rounded-2xl">
     <div>
       <img class="size-48 shadow-xl rounded-md" alt="" src="/img/cover.png" />
     </div>
     <div class="flex items-center md:items-start">
       <span class="text-2xl font-medium">Class Warfare</span>
       <span class="font-medium text-sky-500">The Anti-Patterns</span>
       <span class="flex gap-2 font-medium text-gray-600 dark:text-gray-400">
         <span>No. 4</span>
         <span>•</span>
         <span>2025</span>
       </span>
     </div>
   </div>

Особенности Tailwind:

* Максимально быстрый прототипинг.
* Мобильная адаптивность через модификаторы (например, ``md:flex-row``).
* Поддержка тёмной темы и кастомизации.
* Не нужно писать собственный CSS — всё собирается из утилит.




Разделение интерфейсов на компоненты
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Современные веб-приложения строятся на принципе **компонентности** — интерфейс
разбивается на отдельные части, которые можно разрабатывать, обновлять и
переиспользовать независимо друг от друга.

**Пример: Яндекс Музыка (десктопное приложение)**


Главный экран Яндекс Музыки с множеством компонентов.

На главном экране можно выделить множество компонентов:

* **Альбомы артистов** (плитки с обложками)
* **Чарт треков** (список популярных песен)
* **Проигрыватель** (панель управления музыкой снизу)
* **Рекламный баннер** сбоку
* **Боковое меню** (переходы на страницы: Главная, Радио, Подкасты и т.д.)

Каждый из этих компонентов живёт **независимо**: можно переместить, скрыть или
заменить один компонент, не ломая весь интерфейс.

.. note::
   Такой подход лёг в основу методологий организации кода — одной из самых
   известных является **БЭМ**.


Методология БЭМ
~~~~~~~~~~~~~~~~~~~~

**БЭМ** (Блок-Элемент-Модификатор) — способ организации CSS и структуры
HTML для крупных проектов. Он помогает избежать хаоса в стилях, делает код
масштабируемым и удобным для сопровождения.

**Основные понятия:**

* **Блок** — независимый функциональный компонент страницы.
* **Элемент** — часть блока, которая не имеет смысла вне него.
* **Модификатор** — сущность, определяющая внешний вид или состояние блока/элемента.

Примеры из Яндекс Музыки
~~~~~~~~~~~~~~~~~~~~~~~~

1. **Блоки**

Примеры блоков:
``.menu``, ``.song``, ``.player``, ``.chart``

2. **Элементы блока**

Например, в блоке ``.song``:

* ``.song__title`` — название трека
* ``.song__artist`` — исполнитель
* ``.song__index`` — позиция в чарте
* ``.song__chart-progress`` — индикатор движения в чарте

3. **Модификаторы**

Модификаторы показывают состояние или стиль блока/элемента.  
Например, зелёный треугольник вверх или красный вниз в чарте:

* ``.song__chart-progress_up``
* ``.song__chart-progress_down``

Правила именования БЭМ
~~~~~~~~~~~~~~~~~~~~~~

* **Блоки:**

.. code-block:: css

   .block
   .menu
   .song

* **Элементы:**

.. code-block:: css

   .block__element
   .menu__item
   .song__title
   .song__index

* **Модификаторы:**

.. code-block:: css

   .block_modifier
   .menu__item_active
   .song__chart-progress_down

.. note::
   Методология БЭМ появилась в Яндексе и активно используется в крупных
   проектах. Сегодня её часто заменяют более современные подходы, такие как
   CSS Modules или CSS-in-JS.


Современные подходы к стилизации
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table:: Сравнение методологий
   :header-rows: 1

   * - Методология
     - Принцип работы
     - Плюсы
     - Минусы
   * - **БЭМ**
     - HTML/CSS, строгие имена
     - Простота поддержки больших проектов, читаемость
     - Длинные шаблонные имена, требуется дисциплина
   * - **CSS Modules**
     - Классы + хэш
     - Нет конфликтов имён, локальные стили
     - Требуется сборка (Webpack/Vite), меньше наглядности
   * - **CSS-in-JS**
     - Стили в JS/TS
     - Локальные стили, динамические пропсы
     - Производительность, сложность дебага, размер JS
   * - **PostCSS**
     - AST + плагины
     - Автоматизация, минификация, поддержка будущих стандартов
     - Зависимость от плагинов, требуется сборка


Примеры кода
~~~~~~~~~~~~

**CSS Modules:**

.. code-block:: css

   .button { background: blue; color: white; }

.. code-block:: javascript

   import styles from './button.module.css';
   <button className={styles.button}>Кнопка</button>

**CSS-in-JS (Styled Components):**

.. code-block:: javascript

   import styled from 'styled-components';

   const Button = styled.a<{ $primary?: boolean; }>`
     --accent-color: white;
     background: transparent;
     border-radius: 3px;
     border: 1px solid var(--accent-color);
     color: var(--accent-color);
     display: inline-block;
     margin: 0.5rem 1rem;
     padding: 0.5rem 0;
     transition: all 200ms ease-in-out;
     width: 11rem;

     &:hover { filter: brightness(0.85); }
     &:active { filter: brightness(1); }

     ${props => props.$primary && `
       background: var(--accent-color);
       color: black;
     `}
   `

**PostCSS (пример конфигурации):**

.. code-block:: javascript

   module.exports = {
     plugins: [
       require('autoprefixer'),
       require('postcss-nested'),
       require('cssnano')({ preset: 'default' }),
     ],
   };



TypeScript: статическая типизация в JavaScript
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~


JavaScript — динамический язык, а это значит, что многие ошибки
возникают только во время выполнения.  

**TypeScript** — это надстройка над JavaScript, которая добавляет:

* **Статическую типизацию**
* Контроль ошибок на этапе компиляции
* Более читаемый и поддерживаемый код


Типы данных
~~~~~~~~~~~

TypeScript расширяет стандартные типы JavaScript и добавляет новые.

+------------+-----------------------------------------------------+
| Тип        | Пример                                              |
+============+=====================================================+
| string     | let name: string = "Alice";                         |
+------------+-----------------------------------------------------+
| number     | let age: number = 25;                               |
+------------+-----------------------------------------------------+
| boolean    | let isActive: boolean = true;                       |
+------------+-----------------------------------------------------+
| null       | let n: null = null;                                 |
+------------+-----------------------------------------------------+
| undefined  | let u: undefined;                                   |
+------------+-----------------------------------------------------+
| array      | let arr: number[] = [1,2,3];                        |
+------------+-----------------------------------------------------+
| object     | let obj: { id: number, name: string };              |
+------------+-----------------------------------------------------+

Дополнительные типы
~~~~~~~~~~~~~~~~~~~

+----------+-------------------------------------------------------------+
| Тип      | Пример                                                      |
+==========+=============================================================+
| tuple    | let user: [string, number] = ['Alice', 25];                 |
+----------+-------------------------------------------------------------+
| enum     | enum Role { Admin = 'admin', User = 'user' }                |
+----------+-------------------------------------------------------------+
| any      | let value: any = 42; value = "text";                        |
+----------+-------------------------------------------------------------+
|| unknown || let value: unknown = 42;                                   |
||         || // value.toFixed() ❌ пока не проверим                     |
+----------+-------------------------------------------------------------+
| never    | function fail(msg: string): never { throw new Error(msg); } |
+----------+-------------------------------------------------------------+
| void     | function log(msg: string): void { console.log(msg); }       |
+----------+-------------------------------------------------------------+


Интерфейсы и типы
~~~~~~~~~~~~~~~~~~

**Interface** и **type** позволяют описывать структуры объектов:

.. code-block:: typescript

   interface Product {
       id: number;
       title: string;
   }

   type User = {
       id: number;
       name: string;
   };

**Расширение интерфейсов:**

.. code-block:: typescript

   interface A { a: string; }
   interface B extends A { b: number; }

**Объединение типов:**

.. code-block:: typescript

   type A = { a: string };
   type B = A & { b: number };


Дженерики
~~~~~~~~~

Дженерики позволяют делать типы универсальными:

.. code-block:: typescript

   interface ApiResponse<T> {
       data: T;
       error?: string;
   }

   const response: ApiResponse<number[]> = {
       data: [1, 2, 3],
   };


Utility Types
~~~~~~~~~~~~~

TypeScript предоставляет встроенные утилиты для трансформации типов:

+----------------------+--------------------------------------------------+
| Тип                  | Пример                                           |
+======================+==================================================+
| Partial<T>           | type User = { id: number; name: string };        |
|                      | const update: Partial<User> = { name: 'Alice'}   |
+----------------------+--------------------------------------------------+
| Pick<T, K>           | type UserPreview = Pick<User, 'id' | 'name'>     |
+----------------------+--------------------------------------------------+
| Omit<T, K>           | type UserForm = Omit<User, 'id'>                 |
+----------------------+--------------------------------------------------+
| ReturnType<T>        | type User = ReturnType<typeof getUser>           |
+----------------------+--------------------------------------------------+


Типизация fetch
~~~~~~~~~~~~~~~~

.. code-block:: typescript

   type Post = {
       id: number;
       title: string;
   };

   async function fetchPost(id: number): Promise<Post> {
       const res = await fetch(`/api/posts/${id}`);
       if (!res.ok) throw new Error('Request failed');
       const data: Post = await res.json();
       return data;
   }


Конфигурация TypeScript (tsconfig.json)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: json

   {
       "compilerOptions": {
           "target": "ES2020",                     // Целевая версия JS
           "module": "ESNext",                     // Тип модулей
           "moduleResolution": "Node",             // Разрешение модулей как в Node.js
           "lib": ["DOM", "ES2020"],               // Доступные библиотеки (включает fetch)
           "strict": true,                          // Включает все строгие проверки типов
           "esModuleInterop": true,                 // Совместимость с commonjs
           "forceConsistentCasingInFileNames": true,// Проверка регистра в импортах
           "skipLibCheck": true,                    // Пропуск проверки типов в node_modules
           "resolveJsonModule": true,               // Позволяет импортировать .json
           "isolatedModules": true,                 // Обязательно для Babel/Vite
           "noFallthroughCasesInSwitch": true,     // Защита от забытых break в switch
           "noImplicitAny": true                     // Явно запрещает неуказанные типы
       },
       "include": ["src"],                         // Каталог с исходниками
       "exclude": ["node_modules", "dist"]        // Исключения
   }



JSX/TSX
~~~~~~~

**JSX/TSX** — синтаксическое расширение JavaScript/TypeScript для написания React-компонентов.
Позволяет описывать дерево UI «как HTML» прямо в коде.

.. code-block:: typescript

   type Props = {
     name: string;
   };

   function Greeting({ name }: Props) {
     return <h1>Hello, {name}</h1>;
   }

Основные правила JSX
~~~~~~~~~~~~~~~~~~~~

- Имя компонента **с большой буквы** (``<Greeting />``), HTML-теги — с маленькой (``<div>``).
- Должен быть **один корневой элемент** (или используйте ``<>...</>`` — фрагмент).
- JS-выражения внутри ``{ ... }`` (например, ``{count + 1}``).
- Атрибуты — в **camelCase**: ``className``, ``onClick``, ``htmlFor``.
- Условный рендеринг: тернарный оператор или логическое И.
- Списки рендерятся через ``Array.map`` и **ключи ``key``**.

.. code-block:: typescript

   // Условный рендеринг и списки
   function List({ items }: { items: string[] }) {
     return (
       <ul>
         {items.length === 0 ? (
           <li>Empty</li>
         ) : (
           items.map((it) => <li key={it}>{it}</li>)
         )}
       </ul>
     );
   }

React: зачем он
~~~~~~~~~~~~~~~

**React** — библиотека для создания пользовательских интерфейсов.

Преимущества:

- Упрощает работу с UI (декларативный подход).
- Переиспользуемые компоненты.
- Большая экосистема, активное сообщество.
- Идеален для SPA: маршрутизация, состояние, данные.
- Производительность через виртуальный DOM и точечные обновления.

Компоненты
~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Тип
     - Когда использовать
     - Особенности
   * - **Функциональные**
     - Стандарт сегодня. 99% случаев.
     - Хуки, проще тестировать, меньше кода.
     
   * - **Классовые**
     - В основном для **error boundary**.
     - Методы жизненного цикла, ``componentDidCatch``.
     
Реактивность и данные
~~~~~~~~~~~~~~~~~~~~~

**Реактивность** — UI обновляется при изменении данных.

Источники данных:

- **props** — входные данные от родителя, **только для чтения**;
- **state** — локальное состояние компонента (``useState``);
- **context** — глобальные значения для дерева (``useContext``).

.. list-table::
   :header-rows: 1

   * - Сущность
     - Где хранится
     - Кто изменяет
     - Вызывает ли ререндер
     - Для чего
   * - **props**
     - У родителя
     - Родитель
     - Да (у ребёнка)
     - Передача данных вниз
   * - **state**
     - Внутри компонента
     - Сам компонент
     - Да (владельца)
     - Локальные интеракции
   * - **context**
     - Провайдер
     - Провайдер
     - Да (потребителей)
     - Глобальные настройки (тема, язык, пользователь)
   * - **ref**
     - Внутри компонента
     - Сам компонент
     - **Нет**
     - DOM-ссылки, изменяемые значения без ререндера

useState
~~~~~~~~

.. code-block:: typescript

   import { useState } from 'react';

   export function Counter() {
     const [count, setCount] = useState(0);
     return (
       <div>
         <p>Count: {count}</p>
         <button onClick={() => setCount((c) => c + 1)}>+</button>
       </div>
     );
   }

Почему «просто переменная» не работает?

.. code-block:: typescript

   let count = 0;
   function App() {
     return <button onClick={() => count++}>Не работает</button>; // UI не изменится
   }

Обновления состояния «батчатся» (склеиваются). Чтобы **несколько раз подряд** увеличить значение — используйте **функциональные обновления**:

.. code-block:: typescript

   const [age, setAge] = useState(42);

   function handleClickWrong() {
     setAge(age + 1); // 43
     setAge(age + 1); // 43 (а не 44) — использует всё ещё старое age
     setAge(age + 1); // 43
   }

   function handleClickRight() {
     setAge((a) => a + 1); // 43
     setAge((a) => a + 1); // 44
     setAge((a) => a + 1); // 45
   }

.. tip::
   Для объектного состояния **не происходит мерджа**, нужно копировать вручную:
   ``setUser((u) => ({ ...u, name: 'Alice' }))``.

useEffect
~~~~~~~~~

**Эффект** — побочное действие (не про сам рендер): запросы, подписки, таймеры, синхронизация.

Синтаксис:

.. code-block:: typescript

   import { useEffect } from 'react';

   useEffect(() => {
     // действие
     return () => {
       // очистка (опционально)
     };
   }, [deps]);

Когда запускается:

- ``[]`` — один раз после маунта;
- ``[value]`` — после маунта и при изменении ``value``;
- без массива — **после каждого рендера**.

Примеры:

.. code-block:: typescript

   // 1) document.title
   useEffect(() => {
     document.title = `You clicked ${count} times`;
   }, [count]);

.. code-block:: typescript

   // 2) fetch c отменой
   useEffect(() => {
     const ac = new AbortController();
     fetch('/api/data', { signal: ac.signal })
       .then((r) => r.json())
       .then(setData)
       .catch((e) => {
         if (e.name !== 'AbortError') console.error(e);
       });
     return () => ac.abort();
   }, []);

.. code-block:: typescript

   // 3) подписка и очистка
   useEffect(() => {
     const handler = () => console.log('resized');
     window.addEventListener('resize', handler);
     return () => window.removeEventListener('resize', handler);
   }, []);

.. warning::
   Частая ошибка — **забыть зависимости** или положить в зависимости «лишнее».
   Держите эффекты маленькими и специализированными; всё, что используется внутри, обычно должно быть в ``[deps]``.

useRef
~~~~~~

Хранит **изменяемое значение**, которое **не вызывает** ререндер, или ссылку на DOM-узел.

.. code-block:: typescript

   import { useEffect, useRef } from 'react';

   function InputFocus() {
     const inputRef = useRef<HTMLInputElement>(null);
     useEffect(() => {
       inputRef.current?.focus();
     }, []);
     return <input ref={inputRef} />;
   }

.. code-block:: typescript

   function ClicksCounter() {
     const clicks = useRef(0);
     const handle = () => {
       clicks.current += 1;      // меняется, но не вызывает ререндер
       console.log(clicks.current);
     };
     return <button onClick={handle}>Click</button>;
   }

useContext и контекст
~~~~~~~~~~~~~~~~~~~~~

Когда нужен Context: тема (light/dark), текущий пользователь, язык, глобальные настройки.

.. code-block:: typescript

   import { createContext, useContext } from 'react';

   const ThemeContext = createContext<'light' | 'dark'>('light');

   function App() {
     return (
       <ThemeContext.Provider value="dark">
         <ThemedText />
       </ThemeContext.Provider>
     );
   }

   function ThemedText() {
     const theme = useContext(ThemeContext);
     return <p>Текущая тема: {theme}</p>;
   }

Контекст + состояние (кортеж значений):

.. code-block:: typescript

   type ThemeTuple = [theme: 'light' | 'dark', setTheme: (t: 'light' | 'dark') => void];
   const ThemeStateContext = createContext<ThemeTuple>(['light', () => {}]);

.. tip::
   Чтобы снизить лишние ререндеры потребителей, передавайте **мемоизированное** значение:
   ``<Provider value={useMemo(() => ({...}), [deps])}>``.

useReducer (для полноты списка)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Альтернатива ``useState`` для сложной логики или нескольких под-состояний.

.. code-block:: typescript

   import { useReducer } from 'react';

   type State = { count: number };
   type Action = { type: 'inc' } | { type: 'dec' } | { type: 'set'; payload: number };

   function reducer(state: State, action: Action): State {
     switch (action.type) {
       case 'inc': return { count: state.count + 1 };
       case 'dec': return { count: state.count - 1 };
       case 'set': return { count: action.payload };
       default:    return state;
     }
   }

   function CounterR() {
     const [state, dispatch] = useReducer(reducer, { count: 0 });
     return (
       <>
         <p>{state.count}</p>
         <button onClick={() => dispatch({ type: 'inc' })}>+</button>
         <button onClick={() => dispatch({ type: 'dec' })}>-</button>
       </>
     );
   }

Шпаргалка по хукам
~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Хук
     - Что делает
     - Сигнатура
     - Когда срабатывает
     - Частая ошибка
   * - **useState**
     - Локальное состояние
     - ``const [v, setV] = useState<T>(init)``
     - При вызове ``setV``
     - Мутировать состояние вместо копии; не использовать функциональные обновления
   * - **useEffect**
     - Побочные эффекты
     - ``useEffect(cb, deps?)``
     - После рендера (с учётом ``deps``)
     - Неполные зависимости; нет очистки подписок
   * - **useContext**
     - Доступ к контексту
     - ``useContext(Ctx)``
     - При изменении ``value`` в Provider
     - Прокидывать огромные объекты → лишние ререндеры
   * - **useReducer**
     - Управление сложным состоянием
     - ``const [s, d] = useReducer(r, init)``
     - При ``dispatch``
     - Держать логику вне редьюсера; мутировать ``state``
   * - **useRef**
     - DOM-ссылка/мут. значение без ререндера
     - ``const r = useRef<T>(init)``
     - Не влияет на рендер
     - Ожидать ререндер при изменении ``ref.current``

Virtual DOM и ключи (key)
~~~~~~~~~~~~~~~~~~~~~~~~~~

**Virtual DOM** — промежуточное представление UI. Алгоритм сравнения (reconciliation) находит минимальные изменения и обновляет **только нужные** части реального DOM.

Ключи помогают сопоставить элементы при изменениях списка.

Правила для ``key``:

- Должны быть **стабильными и уникальными** (ID, а не индекс массива).
- Не меняйте ``key`` без необходимости — это **размонтирует** и смонтирует заново.

.. code-block:: typescript

   const todos = [
     { id: 1, text: 'Buy milk' },
     { id: 2, text: 'Walk dog' }
   ];

   export function TodoList() {
     return (
       <ul>
         {todos.map((t) => (
           <li key={t.id}>{t.text}</li>
         ))}
       </ul>
     );
   }

Процесс обновления
~~~~~~~~~~~~~~~~~~

1. Пользователь вызывает ``setState`` / ``dispatch``.
2. React создаёт **новый Virtual DOM**.
3. Сравнивает с предыдущим (**diff**).
4. Находит **минимальный набор изменений**.
5. Обновляет **только изменившиеся** узлы реального DOM.

Однонаправленный поток данных
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Данные идут **сверху вниз**: родитель → дети. Дочерний **не меняет** состояние родителя напрямую — только через **колбэки**, переданные в props.

.. code-block:: typescript

   import { useState } from 'react';

   function Parent() {
     const [count, setCount] = useState(0);
     return <Child value={count} onIncrement={() => setCount((c) => c + 1)} />;
   }

   function Child({
     value,
     onIncrement,
   }: {
     value: number;
     onIncrement: () => void;
   }) {
     return (
       <div>
         <p>Count: {value}</p>
         <button onClick={onIncrement}>+</button>
       </div>
     );
   }

Почему это важно?

- Проще отлаживать: всегда видно источник изменений.
- Предсказуемость поведения.
- Упрощает архитектуру больших приложений.

Практические типы TSX
~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1

   * - Ситуация
     - Тип
     - Пример
   * - Дети компонента
     - ``children: React.ReactNode``
     - ``type CardProps = { children: React.ReactNode }``
   * - Обработчик клика
     - ``(e: React.MouseEvent<HTMLButtonElement>) => void``
     - ``<button onClick={(e) => ...} />``
   * - Ссылка на элемент
     - ``useRef<HTMLInputElement>(null)``
     - ``const ref = useRef<HTMLInputElement>(null)``
   * - Пропсы опционально
     - ``prop?: T``
     - ``function A({ x = 0 }: { x?: number })``

Чек-лист по эффектам
~~~~~~~~~~~~~~~~~~~~

- Разделяйте независимые эффекты (несколько ``useEffect`` вместо одного большого).
- Включайте в ``deps`` **всё**, что используется внутри эффекта.
- Для запросов — **AbortController** и очистка.
- Не читать/писать DOM без необходимости (лучше данные → JSX).
- Для анимаций — ``requestAnimationFrame`` и очистка.

Типичные анти-паттерны
~~~~~~~~~~~~~~~~~~~~~~

- ``setState(obj)`` с мутацией ``obj`` → состояние «залипает».
- ``key={index}`` в изменяемых списках.
- «Лишний контекст»: передача огромного объекта ``value`` → массовые ререндеры.
- Эффект без зависимостей, который зависит от пропсов/стейта.
- Хранить то, что можно вычислить, **в state** вместо мемоизации.
