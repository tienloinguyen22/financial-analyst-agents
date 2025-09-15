### Notes

Migreate Up
```bash
migrate -path ./migrations -database "postgresql://postgres:postgres@localhost:5432/financial_analyst_agents?sslmode=disable" up
```

Migrate Create
```bash
migrate create -ext sql -dir ./migrations <migration-name>
```
