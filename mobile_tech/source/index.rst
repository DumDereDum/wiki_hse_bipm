.. Современные технологии мобильной разработки  master file, created by
   sphinx-quickstart on Mon Jul 21 17:51:16 2025.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

Современные технологии мобильной разработки
===========================================


.. contents::
   :local:
   :depth: 2

1. Обязательные данные
----------------------

+--------------------------+-------------------------------------------------------------+
| **Часы (общие)**         | 152                                                         |
+--------------------------+-------------------------------------------------------------+
| **Часы (аудиторные)**    | 20                                                          |
+--------------------------+-------------------------------------------------------------+
| **Язык**                 | русский                                                     |
+--------------------------+-------------------------------------------------------------+
| **Кредиты**              | 3                                                           |
+--------------------------+-------------------------------------------------------------+
| **Преподаватель**        | Лейкин Максим Валентинович                                  |
+--------------------------+-------------------------------------------------------------+
| **Где читается**         | ФИМКН (Нижний Новгород)                                     |
+--------------------------+-------------------------------------------------------------+
| **Направление**          | 09.03.04. Программная инженерия                             |
+--------------------------+-------------------------------------------------------------+

2. Информация о преподавателе
-----------------------------

- **ФИО:** Лейкин Максим Валентинович  
- **Учёная степень:** Кандидат физико-математических наук

3. Программа курса
------------------

Проектный семинар является продолжением учебного курса «Разработка мобильных приложений для платформы Android» Его цель – дальнейшее расширение и углубление у студентов знаний о платформе Android и навыков разработки мобильного программного обеспечения для данной платформы. Программа предусматривает лекции, практические занятия и самостоятельную работу студентов.


4. Конспект лекций
------------------

Лекция 1. Approaches to cross-platform mobile development
---------------------------------------------------------

1. Platform Native
~~~~~~~~~~~~~~~~~~

**Языки:**

- iOS - Swift/Objective‑C
- Android - Kotlin/Java

**Архитектура:**

**Плюсы:**

- Высокая производительность
- Полный доступ ко всем API платформы
- Компактный размер финального приложения

**Минусы:**

- Две кодовые базы → удвоенные усилия поддержки
- Более длительный time‑to‑market
- Повышенные затраты разработки

2. Cross‑Platform Hybrid (Ionic/Cordova)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Подход:** веб‑приложение на HTML/CSS/JS внутри WebView

**Плюсы:**

- Общая кодовая база и команда
- Быстрые OTA‑обновления (CodePush)
- Доступ к нативным функциям через плагины

**Минусы:**

- Низшая производительность и нативность UI
- Сложности с интеграцией «тяжёлых» нативных модулей

3. Cross‑Platform Native (React Native, Xamarin, Flutter, KMM)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Архитектура:** общий доменный слой + отдельные UI‑слои под каждую платформу

**Плюсы:**

- Единый бэклог и экономия ресурсов
- Близкая к нативной скорость и поведение UI

**Минусы:**

- Необходимость «мостов» для сторонних нативных библиотек
- Внимательный контроль производительности в тяжёлых сценариях

4. Cross‑Platform Immersive (Unity, Unreal)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Особенности:** 3D‑рендеринг, VR/AR, игровые движки

**Плюсы:**

- Повторное использование кода и ассетов
- Мощный инструментарий для оптимизации графики

**Минусы:**

- Большой размер сборки, высокая нагрузка на батарею
- Отсутствие «из коробки» нативных UI‑элементов
- Лицензирование для коммерции

5. Progressive Web App (PWA)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Технологии:** HTML/JS/CSS, Service Worker, Web Manifest

**Плюсы:**

- Бесплатная публикация без магазинов приложений
- Единая кодовая база для веба и мобайла
- Всегда актуальная версия из бэкенда

**Минусы:**

- Ограниченный доступ к нативным API
- Нестабильная поддержка PWA на iOS
- Сложности кросс‑браузерной совместимости

6. Сравнение и выбор подхода
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Критерии:**

- Целевые платформы
- Бизнес‑требования (AR/VR, ML, Bluetooth и т. д.)
- Бюджет и сроки
- Экспертиза команды


Лекция 2. Flutter Development
-----------------------------

1. Цель и история Dart
~~~~~~~~~~~~~~~~~~~~~~

- Цель: создавать высококачественные клиентские приложения для веба, сервера и мобильных устройств.  
- Премьера: GOTO Conference, Орхус (Дания), 10–12 октября 2011  
- Создатели: Ларс Бак и Каспер Лунд (Google)  
- Релизы:  
  - Dart 1.0 — 14 ноября 2013  
  - Стабильная ветка 2.x (напр. 2.19.2 от 8 февраля 2023)  

2. Парадигмы и типизация
~~~~~~~~~~~~~~~~~~~~~~~~

- Класс‑ориентированный: всё — объект (включая примитивы).  
- Поддержка опциональной статической типизации.  
- Единственное наследование + mixins для композиции.  
- Синтаксис, близкий к Java/C#/JavaScript.  
- Двухрежимный механизм выполнения:  
  - JIT для быстрого цикла «edit–compile–run» при разработке  
  - AOT для оптимизированного кода в продакшне  

3. Структура «Hello, Dart!»
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: dart

    void main(List<String> args) {
        print('Hello, Dart!');
    }

- `main()` — обязательная точка входа.  
- Принимает необязательный список аргументов `List<String>`.

4. Основы синтаксиса
~~~~~~~~~~~~~~~~~~~~

Комментарии  
  Однострочные (`// …`), многострочные (`/* … */`)

Переменные и типы  
  `var name = 'Bob';`  
  `int age = 30;`  
  Поддерживаются `int`, `double`, `String`, `bool`, `List`, `Map`, `Set` и др.

Строковая интерполяция  
  `"$user is $age years old"`  
  `"3 + 5 = ${3 + 5}"`

5. Коллекции и управляющие конструкции
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

List:  

.. code-block:: dart

    var nums   = [1, 2, 3];
    var cities = ['Tokyo', 'London', 'Moscow'];

Map:  

.. code-block:: dart

    var capitals = {'RU': 'Moscow', 'JP': 'Tokyo'};

Управление потоком:  
- `if` / `else if` / `else`  
- Циклы: `for`, `for-in`, `while`, `do-while`  
- `switch` / `case` (поддержка строк)

6. Функции и лямбда-выражения
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Топ‑level и методы в классах (instance/static).  

Однострочные функции:  

.. code-block:: dart

    int sq(int x) => x * x;

- Вложенные функции и передача функций как параметров.

7. Опциональные параметры и cascade
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Позиционные параметры в `[]`:  

.. code-block:: dart

    void greet(String msg, [String user = 'Guest']) { … }

Именованные параметры в `{}`:  

.. code-block:: dart

    void config({bool debug = false, String? mode}) { … }

Cascade-оператор (`..`) для цепочки вызовов:  

.. code-block:: dart

    var buf = StringBuffer()
      ..write('Hello')
      ..write(' Dart');

8. Объектно‑ориентированность и mixins
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Все классы наследуют от `Object`.  

Mixins:  

.. code-block:: dart

    mixin Swimming { void swim() => print('Swimming'); }
    class Duck with Swimming { }

Ограничение через `on`:  

.. code-block:: dart

    mixin Flyer on Bird { void fly() => print('Flying'); }

9. Итоги и преимущества Dart для Flutter
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 
- Сбалансированная модель типизации.  
- Мощный инструмент для высокопроизводительного UI (Flutter).  
- Единство кода для разных платформ (web, mobile, desktop).

Лекция 3. Flutter Development 2
-------------------------------

1. Что такое Flutter?
~~~~~~~~~~~~~~~~~~~~~

- Кроссплатформенный UI-фреймворк от Google  
- Разработка под Android, iOS, Web, Desktop  
- Поддержка **stateful hot reload** в разработке  
- Компиляция:  
  - в машинный код (x64/ARM) для мобильных  
  - в JavaScript для web  
- Лицензия BSD, богатая экосистема

----

2. Архитектура Flutter (слоистая модель)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Flutter состоит из нескольких независимых слоёв:

**Embedder**  
Интеграция с ОС, управление окнами, вводом, жизненным циклом  
Платформозависимые языки: Java (Android), Obj-C (iOS), C++ (Windows)

**Engine**  
Написан на C++  
Использует **Skia** для рендеринга  
Реализует `dart:ui` — низкоуровневое API для фреймворка

**Framework**  
Написан на Dart  
Виджеты, анимации, жесты, layout, Material/Cupertino

**App (ваш код)**  
UI, бизнес-логика, виджеты

----

3. Анатомия Flutter-приложения
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

+-----------------+---------------------------------------------------+
| Слой            | Ответственность                                   |
+=================+===================================================+
| Dart App        | Виджеты, логика, структура UI                     |
+-----------------+---------------------------------------------------+
| Framework       | Высокоуровневые API, layout, ввод, accessibility  |
+-----------------+---------------------------------------------------+
| Engine          | Рендеринг, компиляция, текст, `dart:ui`           |
+-----------------+---------------------------------------------------+
| Embedder        | Взаимодействие с ОС, ввод, отображение            |
+-----------------+---------------------------------------------------+
| Runner          | Сборка и запуск приложения на целевой платформе   |
+-----------------+---------------------------------------------------+

----

4. Реактивный UI
~~~~~~~~~~~~~~~~

- Flutter — псевдо-декларативный реактивный фреймворк  
- UI = f(состояния)  
- Метод **build()** создаёт описание интерфейса  
- Интерфейс пересоздаётся при изменении состояния  
- Объекты во Flutter создаются и удаляются очень быстро (спасибо Dart)

----

5. Виджеты
~~~~~~~~~~

- Всё — **виджеты** (в том числе layout, кнопки, padding и т.д.)  
- Иерархия виджетов: родитель → дети  
- В Flutter нет "перерисовки" — просто создаются новые виджеты  
- Примеры:

.. code-block:: dart

    Center(
      child: Text('Centered')
    )

- Flutter имеет два набора стилей:  
  - Material (Android)  
  - Cupertino (iOS)

----

6. Stateless и Stateful виджеты
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**StatelessWidget**  
Без внутреннего состояния

**StatefulWidget**  
Хранит изменяемое состояние в объекте State  
При изменении — вызывается `setState()`, что приводит к повторному вызову `build()`

Преимущество: состояние отделено от UI и сохраняется при пересоздании.

----

7. Layout через композицию
~~~~~~~~~~~~~~~~~~~~~~~~~~

- Вместо встроенных свойств — виджеты: `Padding`, `Align`, `Row`, `Column`  
- Пример: для центрирования не свойство, а виджет `Center`  
- `Container` — универсальный виджет, построенный из базовых компонентов

----

8. Рендеринг
~~~~~~~~~~~~

- Flutter НЕ использует нативные виджеты платформы  
- Отрисовывает сам с помощью Skia  
- Обеспечивает одинаковый внешний вид на всех устройствах  
- Dart-код компилируется в нативный код

----

9. Взаимодействие с платформой
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

**Platform Channels**  
Общение между Dart и нативным кодом (Kotlin, Swift)  
Передача данных через сериализацию

**FFI (`dart:ffi`)**  
Прямой вызов C-функций (в т.ч. из Rust, Go)  
Быстрее, чем Platform Channels

**Platform Views**  
Встраивание нативных виджетов (например, `WebView`, `MapView`)  
Виджеты: `AndroidView`, `UiKitView`

**Встраивание Flutter в существующие приложения**  
Flutter может быть модулем в Android/iOS приложении  
Встраивается как зависимость Gradle/Xcode или как бинарник (AAR/Framework)

----

10. Установка Flutter
~~~~~~~~~~~~~~~~~~~~~

#. Скачать SDK: https://docs.flutter.dev/get-started/install  
#. Установить плагины Dart и Flutter в Android Studio  
#. Создать проект:

.. code-block:: console

    flutter create my_app

#. Запуск на устройстве или эмуляторе  

----

11. Пример: Hello World
~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: dart

    void main() => runApp(HelloWorld());

    class HelloWorld extends StatelessWidget {
      @override
      Widget build(BuildContext context) {
        return MaterialApp(
          home: Scaffold(
            appBar: AppBar(title: Text('GFG')),
            body: Center(child: Text('Hello World')),
          ),
        );
      }
    }

----

Лекция 4. Flutter Development 3 
-------------------------------

1. Основные механизмы взаимодействия 
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
* Platform Channels – обмен сообщениями между Dart и нативным кодом (Kotlin/Swift).  
* Foreign Function Interface (FFI) – прямые вызовы C-библиотек из Dart (``dart:ffi``).  
* Platform Views – встраивание нативных контролов (``AndroidView``, ``UiKitView``) в иерархию Flutter.  
* Hosting in parent app – интеграция Flutter-модуля в уже существующие Android/iOS-приложения.

----

2. Platform Channels 
~~~~~~~~~~~~~~~~~~~~
MessageCodec:  
* ``StringCodec`` – UTF‑8 строки  
* ``BinaryCodec`` – необработанные бинарные данные (``ByteData``)  
* ``JSONMessageCodec`` – JSON‑строки  
* ``StandardMessageCodec`` – стандартное бинарное кодирование Flutter

Типы каналов:  
* MethodChannel – вызов методов в нативном коде и получение ответа  
* EventChannel – односторонняя передача потоковых событий (например, датчики)  
* BasicMessageChannel – двунаправленный обмен асинхронными сообщениями

----

3. Foreign Function Interface (FFI)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
* Прямой binding к C/C++ (и Rust, Go) без сериализации.  
* Использует ``dart:ffi`` для объявления ``typedef`` и загрузки библиотек.  
* Быстрее Platform Channels, но недоступен в web-сборках.

----

4. Rendering Native Controls (Platform Views)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
* Виджеты: ``AndroidView``, ``UiKitView``.  
* Позволяют отрисовывать и обрабатывать ввод для нативных контролов (например, браузер, карты).  
* Основные функции на Android:  
  - копирование текстуры нативного View → Flutter-сцена  
  - hit‑тестинг и жесты  
  - синхронизация accessibility-дерева  
* Оптимально для сложных контролов, где реимплементация во Flutter нерентабельна.

----

5. Встраивание Flutter в существующее приложение
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
* Flutter-модуль можно добавить:  
  1. как исходный Gradle/Xcode dependency  
  2. как AAR (Android Archive) или iOS Framework  
* Рекомендации по инициализации:  
  - Запускать ``FlutterEngine`` заранее (при старте приложения)  
  - Повторно использовать движок между экранами  

----

6. Работа с камерой во Flutter
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Добавление зависимостей::

  dependencies:
    flutter:
      sdk: flutter
    camera: ^0.10.0
    path_provider: ^2.0.0
    path: ^1.8.0

Инициализация плагинов и получение списка камер::

  // Обязательно перед использованием плагинов
  WidgetsFlutterBinding.ensureInitialized();
  // Получить список доступных камер
  final cameras = await availableCameras();
  final firstCamera = cameras.first;

Создание и инициализация контроллера::

  class _MyCameraState extends State<MyCamera> {
    late CameraController _controller;
    late Future<void> _initializeControllerFuture;

    @override
    void initState() {
      super.initState();
      _controller = CameraController(
        firstCamera,
        ResolutionPreset.high,
      );
      _initializeControllerFuture = _controller.initialize();
    }

    @override
    void dispose() {
      _controller.dispose();
      super.dispose();
    }
  }

Предпросмотр камеры::

  FutureBuilder<void>(
    future: _initializeControllerFuture,
    builder: (context, snapshot) {
      if (snapshot.connectionState == ConnectionState.done) {
        return CameraPreview(_controller);
      } else {
        return const Center(child: CircularProgressIndicator());
      }
    },
  )

Съёмка фото::

  FloatingActionButton(
    onPressed: () async {
      await _initializeControllerFuture;
      final image = await _controller.takePicture();
      // image.path — путь к сохранённому файлу
    },
    child: const Icon(Icons.camera_alt),
  )

Отображение снятого фото::

  Image.file(File(image.path));

----

7. Интеграция Google Maps
~~~~~~~~~~~~~~~~~~~~~~~~~
Установка плагина::

  flutter pub add google_maps_flutter

Получение API‑ключа  
* Зарегистрируйтесь в Google Cloud Console  
* Активируйте API «Maps SDK for Android/iOS»  
* Скопируйте сгенерированный API‑ключ

Добавление ключа в AndroidManifest.xml::

  <application>
    ...
    <meta-data
      android:name="com.google.android.geo.API_KEY"
      android:value="ВАШ_GOOGLE_MAPS_API_KEY"/>
  </application>

Конфигурация для iOS (Info.plist)::

  <key>io.flutter.embedded_views_preview</key>
  <true/>
  <key>GMSApiKey</key>
  <string>ВАШ_GOOGLE_MAPS_API_KEY</string>
  </plist>

Пример использования виджета GoogleMap::

  GoogleMap(
    onMapCreated: (GoogleMapController controller) {
      _mapController = controller;
    },
    initialCameraPosition: const CameraPosition(
      target: LatLng(45.521563, -122.677433),
      zoom: 11.0,
    ),
  )

Лекция5. Kotlin Multiplatform1 
------------------------------
1. Что такое Kotlin Multiplatform (KMP) и ключевые концепции
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
*KMP— технология с открытым исходным кодом от JetBrains для гибкой кроссплатформенной разработки.*

Kotlin Multiplatform— это технология, которая позволяет создавать приложения для различных платформ и эффективно использовать код на них, сохраняя при этом преимущества нативного программирования. Ваши приложения будут работать на **iOS, Android, macOS, Windows, Linux** и других платформах.

KMP был разработан JetBrains с использованием языка Kotlin. Он был выпущен в составе Kotlin1.2 в 2017году в рамках усилий JetBrains по ускорению и упрощению разработки приложений для различных типов устройств.

*Kotlin Multiplatform позволяет совместно использовать код на различных платформах, будь то мобильные устройства, веб-приложения или настольные компьютеры.*  
Платформы, для которых компилируется код, определяются списком целевых платформ.

Каждой целевой платформе соответствует исходный набор, представляющий собой набор исходных файлов со своими зависимостями и параметрами компиляции. Исходные наборы, специфичные для платформы, например, **jvmMain** для JVM, могут использовать платформенно-специфичные библиотеки и API.

Для совместного использования кода между подмножеством целевых платформ используются промежуточные исходные наборы. Например, исходный набор **appleMain** представляет собой код, общий для всех платформ Apple. Код, общий для всех платформ и скомпилированный для всех заявленных целевых платформ, имеет свой собственный исходный набор **commonMain**. Он не может использовать платформенно-специфичные API, но может использовать преимущества многоплатформенных библиотек.

При компиляции для конкретной целевой платформы Kotlin объединяет общий исходный набор, соответствующие промежуточные исходные наборы и исходный набор, специфичный для целевой платформы.

2. Платформы, поддерживаемые KMP и различные подходы к совместному использованию кода с KMP
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
* ''Share a piece of logic''  
  Повысьте стабильность своего приложения, предоставив критическую и изолированную часть приложения для совместного использования. Используйте уже имеющийся код Kotlin повторно, чтобы синхронизировать приложения.

* ''Share logic and keep the UI native''  
  Используйте Kotlin Multiplatform при запуске нового проекта и реализуйте обработку данных и бизнес-логику всего один раз. Сохраняйте нативный пользовательский интерфейс, чтобы соответствовать самым строгим требованиям.

* ''Share up to 100% of the code''  
  С ComposeMultiplatform— современной декларативной структурой для совместного использования универсальных модулей (UL) на нескольких платформах— вы можете совместно использовать до 100% своего кода и при необходимости сохранять собственные интеграции.

.. list-table:: Платформы и уровень стабильности
   :widths: 40 20
   :header-rows: 1

   * - Платформа
     - Уровень стабильности
   * - Android
     - Stable
   * - iOS
     - Stable
   * - Desktop (JVM)
     - Stable
   * - Server-side (JVM)
     - Stable
   * - Web based on Kotlin/Wasm
     - Alpha
   * - Web based on Kotlin/JS
     - Stable
   * - watchOS
     - Best effort
   * - tvOS
     - Best effort

3. Структура проекта КМП
~~~~~~~~~~~~~~~~~~~~~~~~
*Common code*  
Общий код— это код Kotlin, общий для разных платформ. Код Kotlin, общий для разных платформ, обычно находится в каталоге ``commonMain``. Расположение файлов кода важно, поскольку влияет на список платформ, для которых этот код компилируется.

Компилятор Kotlin получает исходный код на вход и в результате создаёт набор платформенно-зависимых двоичных файлов. При компиляции многоплатформенных проектов он может создавать несколько двоичных файлов из одного и того же кода.

Не каждый фрагмент кода Kotlin можно скомпилировать для всех платформ. Компилятор Kotlin предотвращает использование платформенно-зависимых функций или классов в общем коде, поскольку этот код невозможно скомпилировать для другой платформы. В общем коде можно использовать библиотеки Kotlin Multiplatform. Эти библиотеки предоставляют общий API, который может быть реализован по-разному на разных платформах. Например, ``kotlinx.coroutines``— это многоплатформенная библиотека Kotlin, поддерживающая все целевые платформы, но в ней также есть платформенно-зависимая часть, которая преобразует параллельные примитивы ``kotlinx.coroutines`` в параллельные примитивы JDK, например, ``fun CoroutinesDispatcher.asExecutor(): Executor``. Эта дополнительная часть API недоступна в ``commonMain``.

*Targets*  
Определяют платформы, для которых Kotlin компилирует общий код. Например: JVM, JS, Android, iOS, Linux.

A Kotlin target is an identifier that describes a compilation target. It defines the format of the produced binaries, available language constructions, and allowed dependencies.

In Gradle, you declare targets using predefined DSL calls inside the ``kotlin {}`` block::

  kotlin { 
      jvm()         // Declares a JVM target 
      iosArm64()    // Declares a target that corresponds to 64-bit iPhones
  }

*Source Set*  
Исходный набор Kotlin— это набор исходных файлов со своими собственными целевыми объектами, зависимостями и параметрами компиляции. Это основной способ совместного использования кода в многоплатформенных проектах.

Каждый исходный набор в многоплатформенном проекте:

- Имеет уникальное имя для данного проекта  
- Содержит набор исходных файлов и ресурсов, обычно хранящихся в каталоге с именем исходного набора  
- Задаёт набор целевых объектов, в которые компилируется код из этого исходного набора  
- Определяет собственные зависимости и параметры компиляции  

Kotlin предоставляет ряд предопределённых исходных наборов. Один из них — ``commonMain``, который присутствует во всех многоплатформенных проектах и компилируется во все заявленные целевые объекты.

Код в ``commonMain`` компилируется во все объявленные целевые платформы, и Kotlin не позволяет использовать в них какие-либо платформенно-зависимые API. В качестве решения Kotlin создаёт платформенно-зависимые исходные наборы, также называемые платформенно-зависимыми наборами. Каждой целевой платформе соответствует исходный набор платформы, который компилируется только для этой целевой платформы. Например, целевой платформе ``jvm`` соответствует исходный набор ``jvmMain``, который компилируется только для JVM. Kotlin позволяет использовать платформенно-зависимые зависимости в этих исходных наборах.

Компиляция в определённую целевую платформу работает с несколькими исходными наборами. Когда Kotlin компилирует многоплатформенный проект в определённую целевую платформу, он собирает все исходные наборы, помеченные этой целевой платформой, и создаёт из них двоичные файлы.

Во время компиляции в JVM Kotlin выбирает все исходные наборы с меткой «JVM», а именно ``jvmMain`` и ``commonMain``. Затем он компилирует их в файлы классов JVM:

- Если вы хотите, чтобы Kotlin компилировал ваш код для определённой платформы, объявите соответствующую целевую платформу.  
- Чтобы выбрать каталог или исходный файл для хранения кода, сначала определите, для каких целевых платформ вы хотите использовать свой код:  
- Если код используется для всех целевых платформ, его следует объявить в ``commonMain``.  
- Если код используется только для одной целевой платформы, его следует определить в платформенно-зависимом исходном наборе для этой целевой платформы (например, ``jvmMain`` для JVM).  
- Код, написанный в платформенно-зависимых исходных наборах, может обращаться к объявлениям из общего исходного набора. Например, код в ``jvmMain`` может использовать код из ``commonMain``. Однако обратное неверно: ``commonMain`` не может использовать код из ``jvmMain``.

4. Установка в Android Studio и структура проекта
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
*Установите плагин Kotlin Multiplatform Mobile для Android Studio*

Каждый многоплатформенный мобильный проект Kotlin включает три модуля:

- ``shared``— модуль Kotlin, содержащий общую логику для приложений Android и iOS. Он использует Gradle в качестве системы сборки. Общий модуль встраивается в библиотеку Android и фреймворк iOS.  
- ``androidApp``— модуль Kotlin, встроенный в приложение Android. Использует Gradle, зависит от общего модуля и работает как обычная библиотека.  
- ``iOSApp``— проект Xcode, встроенный в приложение iOS. Зависит от общего модуля и использует его как фреймворк iOS или через CocoaPods.  

Общий модуль состоит из трёх наборов исходных кодов: ``androidMain``, ``commonMain`` и ``iosMain``. Набор исходных кодов— это концепция Gradle для логической группировки файлов с собственными зависимостями.

Лекция 6. Kotlin Multiplatform 2 
--------------------------------
1. Ожидаемые и фактические механизмы в КМП и правила
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Ожидаемые и фактические объявления предназначены для доступа к платформенно-специфичным API из модулей Kotlin Multiplatform. Этот механизм позволяет разработчикам определять ожидаемые объявления в общем коде, представляя функциональность, которая должна быть реализована по-разному на каждой платформе. Ожидаемые объявления служат интерфейсами или объявлениями для общих функций. На каждой платформе разработчики предоставляют реальные реализации этих ожидаемых объявлений, используя платформенно-специфичные API и функции. Этот механизм обеспечивает совместное использование кода с учетом платформенно-специфичных различий, позволяя разработчикам создавать нативные приложения для нескольких платформ, используя общую кодовую базу в KMM.

*Правила ожидаемых и фактических деклараций*

Чтобы определить ожидаемые и фактические объявления, следуйте следующим правилам:

- В общем исходном наборе объявите стандартную конструкцию Kotlin. Это может быть функция, свойство, класс, интерфейс, перечисление или аннотация.

- Отметьте эту конструкцию ключевым словом ``expect``. Это ваше ожидаемое объявление. Эти объявления могут использоваться в общем коде, но не должны включать какую-либо реализацию. Вместо этого платформо-зависимый код предоставляет эту реализацию.

- В каждом платформо-зависимом исходном наборе объявите одну и ту же конструкцию в том же пакете и отметьте её ключевым словом ``actual``. Это ваше фактическое объявление, которое обычно содержит реализацию с использованием платформо-зависимых библиотек.

2. Компиляция ожидаемых и фактических деклараций
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Во время компиляции для конкретной целевой платформы компилятор пытается сопоставить каждое найденное им фактическое объявление с соответствующим ожидаемым объявлением в общем коде. Компилятор гарантирует, что:

- Каждое ожидаемое объявление в общем исходном наборе имеет соответствующее фактическое объявление в каждом платформенно-специфичном исходном наборе.

- Ожидаемые объявления не содержат никакой реализации.

- Каждое фактическое объявление находится в том же пакете, что и соответствующее ожидаемое объявление, например, ``org.mygroup.myapp.MyType``.

При генерации результирующего кода для разных платформ компилятор Kotlin объединяет ожидаемые и фактические объявления, соответствующие друг другу. Он генерирует одно объявление с его фактической реализацией для каждой платформы. Каждое использование ожидаемого объявления в общем коде вызывает корректное фактическое объявление в результирующем коде платформы.

3. Ожидаемые и фактические функции
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Вы можете определить тип Identity и фабричную функцию ``buildIdentity()``, которая объявлена в общем исходном наборе и реализована по-разному в исходных наборах платформы:

- В общем случае ``main`` объявляет простой тип и ожидает фабричную функцию:

.. code-block:: kotlin

    package identity

    class Identity(val userName: String, val processID: Long)

    expect fun buildIdentity(): Identity

- В исходном наборе ``jvmMain`` реализуйте решение с использованием стандартных библиотек Java.

.. code-block:: kotlin

    package identity

    import java.lang.System
    import java.lang.ProcessHandle

    actual fun buildIdentity() = Identity(
            System.getProperty("user.name") ?: "None",
            ProcessHandle.current().pid()
    )

- В ``nativeMain`` реализуйте решение с POSIX, используя собственные зависимости:

.. code-block:: kotlin

    package identity

    import kotlinx.cinterop.toKString
    import platform.posix.getlogin
    import platform.posix.getpid

    actual fun buildIdentity() = Identity(
                  getlogin()?.toKString() ?: "None",
                  getpid().toLong()
    )

4. Интерфейсы с ожидаемыми и фактическими функциями
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Если фабричная функция становится слишком большой, рассмотрите возможность использования общего интерфейса ``Identity`` и его реализации по-разному на разных платформах.

Фабричная функция ``buildIdentity()`` должна возвращать ``Identity``, но на этот раз это объект, реализующий общий интерфейс:

- В ``commonMain`` определите интерфейс ``Identity`` и фабричную функцию ``buildIdentity()``:

.. code-block:: kotlin

    // In the commonMain source set:
    expect fun buildIdentity(): Identity

    interface Identity {
          val userName: String
          val processId: Long
    }

- Создайте платформенно-зависимые реализации интерфейса без дополнительного использования ожидаемых и фактических объявлений:

.. code-block:: kotlin

    // In the jvmMain source set:
    actual fun buildIdentity(): Identity = JVMIdentity()

    class JVMIdentity(
             override val userName: String = System.getProperty("user.name") ?: "none",
             override val processID: Long = ProcessHandle.current().pid()
    ) : Identity

.. code-block:: kotlin

    // In the nativeMain source set:
    actual fun buildIdentity(): Identity = NativeIdentity()

    class NativeIdentity(
             override val userName: String = getlogin()?.toKString() ?: "None",
             override val processID: Long = getpid().toLong()
    ): Identity

5. Ожидаемые и фактические свойства
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Вы можете изменить предыдущий пример и ожидать, что свойство ``val`` будет хранить идентификатор.

Отметьте это свойство как ``expect val``, а затем актуализируйте его в исходных наборах платформы:

.. code-block:: kotlin

    // In commonMain source set:
    expect val identity: Identity

    interface Identity {
           val userName: String
           val processId: Long
    }

.. code-block:: kotlin

    // In jvmMain source set:
    actual val identity: Identity = JVMIdentity()

    class JVMIdentity(
          override val userName: String = System.getProperty("user.name") ?: "none",
          override val processID: Long = ProcessHandle.current().pid()
    ): Identity

.. code-block:: kotlin

    // In nativeMain source set:
    actual val identity: Identity = NativeIdentity()

    class NativeIdentity(
          override val userName: String = getlogin()?.toKString() ?: "None",
          override val processID: Long = getpid().toLong()
    ): Identity

6. Ожидаемые и фактические объекты
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Если ожидается, что ``IdentityBuilder`` будет одиночным объектом на каждой платформе, вы можете определить его как ожидаемый объект и позволить платформам актуализировать его:

.. code-block:: kotlin

    // In the commonMain source set:
    expect object IdentityBuilder {
              fun build(): Identity
    }

    class Identity(
         val userName: String,
         val processID: Long
    )

.. code-block:: kotlin

    // In the jvmMain source set:
    actual object IdentityBuilder {
         actual fun build() = Identity(
              System.getProperty("user.name") ?: "none",
              ProcessHandle.current().pid()
         )
    }

.. code-block:: kotlin

    // In the nativeMain source set:
    actual object IdentityBuilder {
         actual fun build() = Identity(
              getlogin()?.toKString() ?: "None",
              getpid().toLong()
         )
    }

7. Реализация Bluetooth
~~~~~~~~~~~~~~~~~~~~~~~
- В общем коде мы объявляем интерфейс ``BluetoothManager`` с функциями, представляющими распространённые операции Bluetooth, такие как инициализация, запуск и остановка обнаружения устройств, а также подключение к Bluetooth-устройству. Ключевое слово ``expect`` указывает на то, что этот интерфейс необходимо реализовать отдельно на каждой платформе.

.. code-block:: kotlin

    expect interface BluetoothManager {
       fun initialize()
       fun startDiscovery()
       fun stopDiscovery()
       fun connectToDevice(device: BluetoothDevice)
       // Other Bluetooth-related functions
    }

- В фактической реализации для Android мы создаём класс ``AndroidBluetoothManager``, реализующий интерфейс ``BluetoothManager``. Внутри реализации мы используем специфичные для Android API Bluetooth для выполнения необходимых операций, таких как инициализация, запуск и остановка обнаружения устройств, а также подключение к Bluetooth-устройству.

.. code-block:: kotlin

    actual class AndroidBluetoothManager: BluetoothManager {
        private val bluetoothAdapter: BluetoothAdapter? = BluetoothAdapter.getDefaultAdapter()

        actual override fun initialize() {
            // Initialize Bluetooth functionality using Android-specific APIs
        }

        actual override fun startDiscovery() {
            // Start Bluetooth device discovery using Android-specific APIs
        }

        actual override fun stopDiscovery() {
            // Stop Bluetooth device discovery using Android-specific APIs
        }

        actual override fun connectToDevice(device: BluetoothDevice) {
            // Connect to the specified Bluetooth device using Android-specific APIs
        }
    }

- В фактической реализации для iOS мы создаём класс ``iOSBluetoothManager``, соответствующий интерфейсу ``BluetoothManager``. Мы используем специфичные для iOS API Bluetooth, такие как ``CBCentralManager``, для реализации таких функций Bluetooth, как инициализация, запуск и остановка обнаружения устройств, а также подключение к Bluetooth-устройству.

.. code-block:: kotlin

    actual class iOSBluetoothManager: BluetoothManager {
        private val centralManager: CBCentralManager = CBCentralManager()

        actual override fun initialize() {
            // Initialize Bluetooth functionality using iOS-specific APIs
        }

        actual override fun startDiscovery() {
            // Start Bluetooth device discovery using iOS-specific APIs
        }

        actual override fun stopDiscovery() {
            // Stop Bluetooth device discovery using iOS-specific APIs
        }

        actual override fun connectToDevice(device: BluetoothDevice) {
            // Connect to the specified Bluetooth device using iOS-specific APIs
        }
    }

8. Сетевое взаимодействие в Kotlin Multiplatform с использованием Ktor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Ktor — это фреймворк с открытым исходным кодом, предназначенный для упрощения разработки сетевых приложений. Ktor, ориентированный на веб-приложения, HTTP-сервисы, мобильные и браузерные приложения, стремится предоставить комплексный кроссплатформенный фреймворк для разработки приложений. Одной из его отличительных особенностей является кроссплатформенный асинхронный HTTP-клиент, который позволяет разработчикам легко отправлять запросы и обрабатывать ответы. Кроме того, Ktor предлагает дополнительные функции, включая аутентификацию, сериализацию JSON и многое другое.

* Ktor — это фреймворк, написанный на Kotlin, который предлагает:

  - Асинхронный: построен на корутинах для неблокирующего ввода-вывода.

  - Легковесный: минимальные накладные расходы и настраиваемые функции.

  - Высокая модульность: вы можете выбрать только необходимые компоненты.

  - Мультиплатформенный: поддерживает как серверную, так и клиентскую разработку.

*Configure Ktor*

- Обновление плагинов Kotlin Gradle. Откройте файл ``gradle/libs.versions.toml`` и обновите версию Kotlin до последней:

.. code-block:: toml

    kotlin = "2.1.10"

- Добавьте зависимости Ktor

Чтобы использовать HTTP-клиент Ktor в вашем проекте, необходимо добавить как минимум две зависимости: клиентскую зависимость и зависимость от движка. В файле ``gradle/libs.versions.toml`` добавьте версию Ktor:

.. code-block:: toml

    [versions]
    ktor = "3.1.1"

- Define the Ktor client and engine libraries:

.. code-block:: toml

    [libraries]
    ktor-client-core = { module = "io.ktor:ktor-client-core", version.ref = "ktor" }
    ktor-client-okhttp = { module = "io.ktor:ktor-client-okhttp", version.ref = "ktor" }
    ktor-client-darwin = { module = "io.ktor:ktor-client-darwin", version.ref = "ktor" }

*Add Dependencies*

- To use the Ktor client in common code, add the dependency ``ktor-client-core`` to the ``commonMain`` source set:

.. code-block:: kotlin

    sourceSets {
         commonMain.dependencies {
             implementation(libs.ktor.client.core)
         }
    }

- Add an engine dependency for each required platform to the corresponding source set:

.. code-block:: kotlin

    androidMain.dependencies {
         implementation(libs.ktor.client.okhttp)
    }

.. code-block:: kotlin

    iosMain.dependencies {
        implementation(libs.ktor.client.darwin)
    }

*Add Coroutines*

- Open the ``gradle/libs.versions.toml`` file and specify the coroutines version and libraries:

.. code-block:: toml

    [versions]
    coroutines = "1.9.0"

    [libraries]
    kotlinx-coroutines-core = { module = "org.jetbrains.kotlinx:kotlinx-coroutines-core", version.ref = "coroutines" }
    kotlinx-coroutines-android = { module = "org.jetbrains.kotlinx:kotlinx-coroutines-android", version.ref = "coroutines" }

- Open the ``build.gradle.kts`` file and add the ``kotlinx-coroutines-core`` dependency to the ``commonMain`` source set:

.. code-block:: kotlin

    sourceSets {
            commonMain.dependencies {
                 implementation(libs.ktor.client.core)
                 implementation(libs.kotlinx.coroutines.core)
            }
    }

- Then, open the ``androidApp/build.gradle.kts`` and add the ``kotlinx-coroutines-android`` dependency:

.. code-block:: kotlin

    dependencies {
            implementation(libs.kotlinx.coroutines.android)
    }

*Shared code*

.. code-block:: kotlin

    package com.example.kmmktor

    import io.ktor.client.*
    import io.ktor.client.request.*
    import io.ktor.client.statement.*

    class Greeting {

        private val client = HttpClient()

        suspend fun greeting(): String {
             val response = client.get("https://ktor.io/docs/")
             return response.bodyAsText()
        }
    }

*Android code*

.. code-block:: kotlin

    class MainActivity: ComponentActivity() {
         override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            setContent {
                MyApplicationTheme {
                   Surface(
                        modifier = Modifier.fillMaxSize(),
                        color = MaterialTheme.colorScheme.background
                   ) {
                       val scope = rememberCoroutineScope()
                       var text by remember { mutableStateOf("Loading") }
                       LaunchedEffect(true) {
                           scope.launch {
                               text = try {
                                   Greeting().greeting()
                               } catch (e: Exception) {
                                    e.localizedMessage ?: "error"
                               }
                           }
                       }
                       GreetingView(text)
                   }
                }
            }
        }
    }

.. code-block:: kotlin

    @Composable
    fun GreetingView(text: String) {
           Text(text = text)
    }

    @Preview
    @Composable
    fun DefaultPreview() {
          MyApplicationTheme {
               GreetingView("Hello, Android!")
          }
    }

9. SQLDelight library
~~~~~~~~~~~~~~~~~~~~~
SQLDelight — мощная библиотека баз данных, разработанная специально для проектов на Kotlin. Эта библиотека упрощает взаимодействие с базами данных, предоставляя типобезопасный подход, реализуемый на этапе компиляции. Она также позволяет разработчикам писать SQL-запросы непосредственно к нашему коду.

Преимущества использования SQLDelight


- Поддержка многоплатформенных проектов Kotlin. SQLDelight обеспечивает единый источник достоверной информации для схемы базы данных. Существующий код SQL можно легко перенести в SQLDelight, просто скопировав его и вставив в файл SQLDelight, что позволит мгновенно генерировать типобезопасные запросы.
- Упор на типобезопасность
- Автоматическая генерация кода
- Эффективность взаимодействия с базой данных
- Строго типизированные схемы баз данных как интерфейсы Kotlin
- Плагины IDE

SQLDelight: добавление зависимостей


In gradle/libs.versions.toml

.. code-block:: toml

    [versions]
    sqldelight = "2.0.1"

    [libraries]
    sqldelight-android = { module = "app.cash.sqldelight:android-driver", version.ref = "sqldelight" }
    sqldelight-native = { module = "app.cash.sqldelight:native-driver", version.ref = "sqldelight" }
    sqldelight-jvm = { module = "app.cash.sqldelight:sqlite-driver", version.ref = "sqldelight" }
    sqldelight-coroutines = { module = "app.cash.sqldelight:coroutines-extensions", version.ref = "sqldelight" }

    [plugins] 
    sqlDelight = { id = "app.cash.sqldelight", version.ref = "sqldelight" }

In your build.gradle.kts shared module

.. code-block:: kotlin

    plugins {
        alias(libs.plugins.sqlDelight)
    }

    androidMain.dependencies {
        implementation(libs.sqldelight.android)
    }

    commonMain.dependencies {
        implementation(libs.sqldelight.coroutines)
    }

    desktopMain.dependencies {
        implementation(libs.sqldelight.jvm)
    }

    iosMain.dependencies {
        implementation(libs.sqldelight.native)
    }

Объявление баз данных


.. code-block:: kotlin

    kotlin {
        sqldelight {
            databases {
                create("YourDatabaseName") { 
                    packageName = "com.example"
                }
            }
        }
    }
5. Лабораторные работы
----------------------

5.1 Описание лабораторных
~~~~~~~~~~~~~~~~~~~~~~~~~

Краткое описание всех лабораторных:

- **Лаб 1**: Разработать мобильное приложение на Flutter, которое выполняет следующие функции:
  
  - При нажатии на кнопку "Сделать фото", открывается камера устройства.
  - Пользователь делает снимок.
  - Сделанное фото отображается на экране приложения.

- **Лаб 2**: Разработать приложение на Flutter, в котором реализована следующая функциональность:
  
  - Отображение карты Google Maps на главном экране приложения.
  - Установка маркера на текущее местоположение пользователя.
  - Возможность добавления новых маркеров по тапу на карту.

- **Лаб 3**: Реализация BluetoothManager в Kotlin Multiplatform (KMP) приложении

  - Создать KMP-проект, состоящий из следующих модулей:
  
    - `shared` (общая бизнес-логика),
    - `androidApp` (Android-клиент),
    - `iosApp` (iOS-клиент).
  
  - Реализовать интерфейс `BluetoothManager` в `shared` модуле.
  - Реализовать платформенные реализации `BluetoothManager` для:
  
    - Android (с использованием `BluetoothAdapter`, `BluetoothLeScanner` и т.п.),
    - iOS (с использованием `CoreBluetooth`).
  
  - Реализовать простой UI (на Android и iOS):
  
    - Кнопка "Start Scan"
    - Кнопка "Stop Scan"
    - Список найденных Bluetooth-устройств (имя + адрес)

- **Лаб 4**: Интеграция Ktor в Kotlin Multiplatform (KMP) приложение

  - Создать KMP-проект с общей бизнес-логикой в `shared` модуле.
  - Добавить зависимость Ktor Client в `shared` модуль.
  - Реализовать простой HTTP-клиент с использованием Ktor, который:
  
    - Выполняет GET-запрос на публичный REST API (`https://jsonplaceholder.typicode.com/posts`)
    - Получает и парсит JSON-ответ
    - Возвращает список объектов (например, `Post(id, title, body)`)
  
  - Отобразить полученные данные на экране Android и/или iOS (на выбор):
  
    - В виде списка
    - С обработкой ошибок

5.2 Примеры выполнения лабораторных
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- https://github.com/AlexTerekhov141/LabFlutter2  
- https://github.com/AlexTerekhov141/LabKmpKtor
6. Вопросы к экзамену
---------------------

#. Какие основные проблемы могут возникать при использовании кросс-платформенных библиотек для разработки мобильных приложений?

#. Как называется кросс-платформенная среда разработки, в которой мобильные приложения можно писать на языке JavaScript?  

#. Какую кросс-платформенную библиотеку предпочтительно выбрать, если главное требование — обеспечение высокой производительности?

#. Какую кросс-платформенную библиотеку предпочтительно выбрать для написания мобильной игры с 3D графикой?  

#. Какая компания занимается разработкой и поддержкой среды разработки Flutter?  

#. Какой язык программирования используется во Flutter?  

#. Какой из слоев в архитектуре Flutter является платформно-зависимым?  

#. Что такое виджет во Flutter?  

#. В чём разница между `StatelessWidget` и `StatefulWidget`?  

#. Для чего используются Platform Channels во Flutter?  

#. Какие платформы поддерживает Kotlin Multiplatform (KMP)? 

#. Какой модуль в Kotlin Multiplatform содержит общий код?  

#. Какая библиотека используется для работы с сетью в Kotlin Multiplatform?  

#. Какая библиотека обеспечивает сериализацию и десериализацию данных в Kotlin Multiplatform?

#. Какая библиотека используется для работы с базами данных в Kotlin Multiplatform?
