# Framework coverage

Guide entries and individual labs are not full framework courses. The baseline inventory is in CONTENT-COVERAGE.md.

The first six exercises per new database series cover Node.js 22.18 node:sqlite, TypeScript 5.9 with Node.js, JDK 21 JDBC, PHP 8.4 PDO, EF Core 10 and Go 1.26 database/sql.

Database series version selection uses [Node.js 22.18 SQLite](https://nodejs.org/download/release/v22.18.0/docs/api/sqlite.html), [TypeScript 5.9](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-9.html), [JDK 21 JDBC](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/PreparedStatement.html), [PHP 8.4](https://www.php.net/releases/8.4/en.php), [PDO](https://www.php.net/manual/en/pdo.prepare.php), [Laravel 12](https://laravel.com/docs/12.x/queries), [EF Core 10](https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-10.0/whatsnew), [Go 1.26](https://go.dev/doc/go1.26) and [database/sql](https://pkg.go.dev/database/sql). PHP has six native PDO and nine Laravel database exercises. Each other new database series has 15. This records documentation selection only.

## Validation and encoding sources

The exercise version labels describe the intended teaching environment. Individual references, partial topical coverage and full supporting courses are different levels of readiness. For exact counts by framework label see [the inventory](CONTENT-COVERAGE.md).

| Stack | Documentation used for selection | Still open |
|---|---|---|
| Python | Existing material retained for [Django 5.2](https://docs.djangoproject.com/en/5.2/), [Flask 3.1](https://flask.palletsprojects.com/en/stable/) and [SQLAlchemy 2.0](https://docs.sqlalchemy.org/en/20/) | FastAPI currently has a reading guide. No new Python series in these batches. |
| JavaScript and TypeScript | [Express 5](https://expressjs.com/en/5x/api.html), [React 19](https://react.dev/versions), [Next.js 16](https://nextjs.org/docs/app/guides/upgrading/version-16), [NestJS validation](https://docs.nestjs.com/techniques/validation), [Angular 21](https://v21.angular.dev/reference/releases), [Vue 3](https://vuejs.org/guide/best-practices/security.html) | Additional full-length framework courses, rendering integration and type checks outside the tested fixtures. |
| Java | [Spring Boot 3.5](https://docs.spring.io/spring-boot/3.5/index.html), [Spring MVC](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-controller/ann-validation.html), [Jakarta EE 11](https://jakarta.ee/specifications/platform/11/), [Validation 3.1](https://jakarta.ee/specifications/bean-validation/3.1/), [Tags 3.0](https://jakarta.ee/specifications/tags/3.0/), [JSON-P 2.1](https://jakarta.ee/specifications/jsonp/2.1/) | Spring Security, Hibernate and integration tests against the application containers. |
| PHP | [Laravel validation](https://laravel.com/docs/12.x/validation), [Blade](https://laravel.com/docs/12.x/blade), [Symfony 7.4](https://symfony.com/doc/7.4/validation.html), [Twig 3](https://twig.symfony.com/doc/3.x/filters/escape.html) | Native PHP and template runtime checks. |
| C# | [ASP.NET Core 10](https://learn.microsoft.com/en-us/aspnet/core/mvc/models/validation?view=aspnetcore-10.0), [Blazor components](https://learn.microsoft.com/en-us/aspnet/core/blazor/components/?view=aspnetcore-10.0) | Razor and Blazor compilation, EF provider tests and deeper sequences. |
| Go | [net/http](https://pkg.go.dev/net/http), [html/template](https://pkg.go.dev/html/template), [Gin 1.11](https://gin-gonic.com/en/blog/releases/release111/), [binding](https://gin-gonic.com/en/docs/binding/binding-and-validation/) | Fiber and GORM courses, Go compilation and driver checks. |

The Angular parser and TypeScript checks ran separately. Neither constitutes an Angular application build. No version is selected for a future course solely because a related framework appears in these sources.
