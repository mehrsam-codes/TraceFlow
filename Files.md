# Project Architecture | معماری پروژه

TraceFlow is designed with a modular architecture. Each module has a specific responsibility, making the project easier to maintain, test, extend, and integrate with other Python applications.

TraceFlow با معماری ماژولار طراحی شده است. هر ماژول مسئولیت مشخصی دارد تا توسعه، نگهداری، آزمایش و گسترش کتابخانه ساده‌تر باشد.

## 1. Core Package | هسته اصلی

### `src/traceflow/__init__.py`

**English:**
Defines the public interface of the TraceFlow package. It allows users to import important classes and functions directly from the package without accessing internal modules.

**فارسی:**
این فایل رابط عمومی (Public API) پکیج TraceFlow را مشخص می‌کند. با استفاده از آن، کاربران می‌توانند کلاس‌ها و توابع اصلی را مستقیماً از خود پکیج وارد کنند، بدون اینکه مجبور باشند مسیر داخلی فایل‌ها را بدانند.

Example:

```python
from traceflow import TraceFlow
```

### `src/traceflow/core.py`

**English:**
Contains the main `TraceFlow` class. It acts as the central entry point of the library and coordinates the tracer, event storage, configuration, and other components.

**فارسی:**
این فایل شامل کلاس اصلی `TraceFlow` است. این کلاس نقطه ورود کاربران به کتابخانه محسوب می‌شود و وظیفه هماهنگ‌سازی بخش‌هایی مانند ردیابی، ذخیره‌سازی رویدادها و تنظیمات را بر عهده دارد.

### `src/traceflow/events.py`

**English:**
Defines the data structures used to represent execution events. An execution event can contain information such as the function name, module name, execution status, duration, start time, and exception details.

**فارسی:**
ساختار داده‌ای رویدادهای اجرای برنامه را تعریف می‌کند. هر رویداد می‌تواند اطلاعاتی مانند نام تابع، نام ماژول، وضعیت اجرا، مدت‌زمان اجرا، زمان شروع و جزئیات خطا را نگهداری کند.

### `src/traceflow/exceptions.py`

**English:**
Defines custom exceptions specific to TraceFlow. These exceptions provide clear and consistent error handling within the library.

**فارسی:**
خطاهای اختصاصی کتابخانه TraceFlow را تعریف می‌کند. این کار باعث می‌شود خطاهای داخلی کتابخانه قابل‌شناسایی‌تر و مدیریت آن‌ها منظم‌تر باشد.

### `src/traceflow/config.py`

**English:**
Manages TraceFlow configuration options. It provides a central place for settings such as error tracking, event collection, and other configurable behaviors.

**فارسی:**
تنظیمات کتابخانه را مدیریت می‌کند. گزینه‌هایی مانند فعال یا غیرفعال‌کردن ثبت خطاها، جمع‌آوری رویدادها و سایر رفتارهای قابل‌تنظیم در این بخش قرار می‌گیرند.

---

## 2. Tracing | ردیابی اجرا

### `src/traceflow/tracing/tracer.py`

**English:**
Implements the function execution tracing mechanism. It is responsible for monitoring function calls, measuring execution duration, recording successful executions, and capturing exceptions while preserving the original exception behavior.

The tracer is intended to support both synchronous and asynchronous Python functions.

**فارسی:**
مکانیزم ردیابی اجرای توابع در این فایل پیاده‌سازی می‌شود. وظایف آن شامل نظارت بر فراخوانی توابع، اندازه‌گیری مدت‌زمان اجرا، ثبت اجرای موفق و ثبت اطلاعات خطاها است؛ درحالی‌که رفتار اصلی استثناها حفظ می‌شود.

این بخش برای پشتیبانی از توابع معمولی (Synchronous) و ناهمگام (Asynchronous) طراحی شده است.

### `src/traceflow/tracing/__init__.py`

**English:**
Defines the package interface for the tracing module and provides a clean way to expose its public components.

**فارسی:**
رابط پکیج بخش Tracing را مشخص می‌کند و امکان دسترسی منظم به اجزای عمومی این بخش را فراهم می‌سازد.

---

## 3. Profiling | تحلیل عملکرد

### `src/traceflow/profiling/profiler.py`

**English:**
Provides performance profiling functionality. It analyzes execution measurements to help developers identify slow functions and potential performance bottlenecks.

**فارسی:**
قابلیت‌های تحلیل عملکرد برنامه را فراهم می‌کند. این بخش اطلاعات مربوط به زمان اجرای توابع را بررسی می‌کند تا توسعه‌دهندگان بتوانند توابع کند و گلوگاه‌های احتمالی عملکرد (Performance Bottlenecks) را شناسایی کنند.

### `src/traceflow/profiling/__init__.py`

**English:**
Defines the package interface for the profiling module.

**فارسی:**
رابط پکیج بخش Profiling را مشخص می‌کند و دسترسی به اجزای این بخش را مدیریت می‌کند.

---

## 4. Storage | ذخیره‌سازی اطلاعات

### `src/traceflow/storage/memory.py`

**English:**
Implements the initial in-memory event storage system. It stores execution events during runtime and provides access to collected data for analysis and reporting.

**فارسی:**
سیستم اولیه ذخیره‌سازی رویدادها در حافظه RAM را پیاده‌سازی می‌کند. این بخش رویدادهای اجرای برنامه را هنگام اجرا نگهداری می‌کند تا بخش‌های تحلیل و گزارش‌گیری بتوانند به آن‌ها دسترسی داشته باشند.

### `src/traceflow/storage/__init__.py`

**English:**
Defines the package interface for the storage module.

**فارسی:**
رابط پکیج بخش Storage را مشخص می‌کند و دسترسی به اجزای ذخیره‌سازی را مدیریت می‌کند.

---

## 5. Analysis | تحلیل داده‌ها

### `src/traceflow/analysis/analyzer.py`

**English:**
Analyzes collected execution events and extracts useful performance statistics. It is intended to identify slow functions, calculate execution statistics, and summarize recorded errors.

**فارسی:**
رویدادهای جمع‌آوری‌شده را تحلیل می‌کند و آمار مفیدی از عملکرد برنامه استخراج می‌کند. قابلیت‌های موردنظر شامل شناسایی توابع کند، محاسبه آمار اجرای توابع و خلاصه‌سازی خطاهای ثبت‌شده است.

### `src/traceflow/analysis/__init__.py`

**English:**
Defines the package interface for the analysis module.

**فارسی:**
رابط پکیج بخش Analysis را مشخص می‌کند و دسترسی به اجزای تحلیل داده‌ها را مدیریت می‌کند.

---

## 6. Exporters | تولید گزارش

### `src/traceflow/exporters/json.py`

**English:**
Converts collected execution events and analysis results into JSON reports. JSON output makes it easier to integrate TraceFlow data with other tools and applications.

**فارسی:**
رویدادهای جمع‌آوری‌شده و نتایج تحلیل را به گزارش‌های JSON تبدیل می‌کند. خروجی JSON امکان استفاده از اطلاعات TraceFlow در ابزارها و برنامه‌های دیگر را فراهم می‌کند.

### `src/traceflow/exporters/html.py`

**English:**
Generates HTML reports from execution data and analysis results. These reports are intended to provide a human-readable presentation of performance statistics and execution information in a web browser.

**فارسی:**
از اطلاعات اجرای برنامه و نتایج تحلیل، گزارش HTML تولید می‌کند. هدف این بخش نمایش قابل‌فهم آمار عملکرد و اطلاعات اجرای برنامه در مرورگر وب است.

### `src/traceflow/exporters/__init__.py`

**English:**
Defines the package interface for the exporters module.

**فارسی:**
رابط پکیج بخش Exporters را مشخص می‌کند و دسترسی به ابزارهای تولید گزارش را مدیریت می‌کند.

---

## 7. Tests | آزمایش‌ها

### `tests/__init__.py`

**English:**
Marks the tests directory as a regular Python package. It is optional for many modern pytest configurations but can be useful for package-based test organization.

**فارسی:**
پوشه تست‌ها را به‌عنوان یک پکیج معمولی پایتون مشخص می‌کند. وجود آن در بسیاری از ساختارهای جدید pytest ضروری نیست، اما می‌تواند برای سازمان‌دهی تست‌ها مفید باشد.

### `tests/test_tracer.py`

**English:**
Contains automated tests for the tracing system, including successful function execution, exception handling, and execution time recording.

**فارسی:**
شامل تست‌های خودکار برای سیستم Tracing است؛ از جمله بررسی اجرای موفق توابع، مدیریت استثناها و ثبت مدت‌زمان اجرا.

### `tests/test_core.py`

**English:**
Tests the main TraceFlow class and verifies that its public methods and interactions with other components behave as expected.

**فارسی:**
کلاس اصلی TraceFlow را آزمایش می‌کند و بررسی می‌کند که متدهای عمومی و ارتباط آن با سایر بخش‌ها مطابق انتظار عمل کنند.

---

## 8. Examples | نمونه کدها

### `examples/basic_usage.py`

**English:**
Provides a simple usage example demonstrating how developers can initialize TraceFlow, trace functions, and inspect collected execution events.

**فارسی:**
یک نمونه ساده از نحوه استفاده از کتابخانه ارائه می‌دهد. توسعه‌دهندگان می‌توانند با مشاهده این فایل، نحوه ساخت نمونه TraceFlow، ردیابی توابع و مشاهده رویدادهای جمع‌آوری‌شده را یاد بگیرند.

---

## Architecture Philosophy | فلسفه معماری

TraceFlow follows a modular and extensible design philosophy:

- **Modularity:** Each component has a clearly defined responsibility.
- **Maintainability:** Modules can be updated and maintained independently.
- **Extensibility:** New storage backends, analyzers, and exporters can be added in the future.
- **Testability:** Individual components can be tested independently.
- **Privacy-conscious design:** Function arguments and return values are not collected by default.

TraceFlow از اصول زیر در طراحی معماری خود پیروی می‌کند:

- **ماژولار بودن:** هر بخش مسئولیت مشخص و مستقلی دارد.
- **نگهداری آسان:** هر ماژول را می‌توان بدون تغییر غیرضروری سایر بخش‌ها توسعه داد.
- **قابلیت گسترش:** در آینده می‌توان سیستم‌های ذخیره‌سازی، تحلیل‌گرها و خروجی‌های جدید اضافه کرد.
- **قابلیت تست:** اجزای مختلف را می‌توان به‌صورت مستقل آزمایش کرد.
- **توجه به حریم خصوصی:** آرگومان‌های توابع و مقادیر بازگشتی به‌صورت پیش‌فرض جمع‌آوری نمی‌شوند.

---

**Development Status | وضعیت توسعه**

TraceFlow is currently under active development. The architecture describes the intended responsibilities of its modules; not all planned components and features are implemented yet.

TraceFlow در حال حاضر در مرحله توسعه فعال قرار دارد. این معماری مسئولیت‌های موردنظر هر ماژول را توضیح می‌دهد و به معنای پیاده‌سازی کامل تمام قابلیت‌ها نیست.