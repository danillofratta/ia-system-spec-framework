# Backend scaffold

This folder contains generated backend code following the layered structure defined by the specs.

Suggested projects:
- `SampleApp.Domain` - domain entities and business rules
- `SampleApp.Application` - commands, queries, handlers, validators, interfaces
- `SampleApp.Infrastructure` - infrastructure services and adapters
- `SampleApp.Infrastructure.Database` - persistence implementation and migrations
- `SampleApp.Contracts` - contracts shared across boundaries
- `SampleApp.Api` - ASP.NET Core API and controllers

Example run command:

```bash
cd src/backend/SampleApp.Api
dotnet run
```
