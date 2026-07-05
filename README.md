# Headhouse

Headhouse is a household budget management web app built with **Flask**, **MongoDB**, and **Jinja2**. It supports user registration & login, annual expense tracking, monthly budget setting, expense categorisation, and over-budget notifications.

## Tech Stack

- **Backend:** Python 3.11, Flask, PyMongo
- **Frontend:** HTML, CSS, Jinja2
- **Database:** MongoDB 7
- **Containerisation:** Docker, Docker Compose

## Getting Started

### Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and [Docker Compose](https://docs.docker.com/compose/)

### Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/dawidburcon/headhouse.git
   cd headhouse
   ```

2. Create a `.env` file in the project root:
   ```dotenv
   MONGO_USER=myAppUser
   MONGO_PASSWORD=yourpassword
   MONGO_DB=HeadhouseDB
   MONGO_HOST=mongo
   MONGO_PORT=27017
   MONGO_AUTH_SOURCE=admin
   SECRET_KEY=your-secret-key
   ```

3. Start the stack:
   ```bash
   docker compose up --build
   ```

4. Open [http://localhost:5000](http://localhost:5000)

### Stopping

```bash
docker compose down
```

To also remove the database volume:
```bash
docker compose down -v
```

### Data sample injection

There is provided seed script with custom data injection. If u want to search through the app without making lots of inserts.

login and password is inside the script

> [!CAUTION]
> Do not use script in production!


```bash
docker compose exec <webapp_container_name> python seed.py
```

## Connecting with MongoDB Compass

Use the following connection string (replace credentials to match your `.env`):
```
mongodb://myAppUser:yourpassword@localhost:27017/HeadhouseDB?authSource=admin
```

## License

MIT License — see [LICENSE](LICENSE) for details.

---

User registration and login functionality.
![rejestracja](https://github.com/dawidburcon/headhouse/assets/120659342/4f017cb4-aa4b-42f5-91c9-ac9a7ffa9796)

Signin in.
![LOGOWANIE](https://github.com/dawidburcon/headhouse/assets/120659342/f1ceea41-fc6f-4a08-a23b-5053a49749d6)

The main dashboard allows users to select different months using the navigation bar. Users can track annual expenses and navigate to previous or future years.
![kalendarz](https://github.com/dawidburcon/headhouse/assets/120659342/0b13c914-7fb2-4234-87cc-8aaa9f548df1)

Budget and expense tracking for the selected month, with the ability to edit and delete expenses. Users can set budgets for each individual month and expense category.
![miesieczne_wydatki_na_plusie](https://github.com/dawidburcon/headhouse/assets/120659342/c42f8ee4-652f-4ef4-b7b1-3bb9df1c24e1)

Adding new expense.
![dodawanie_wydatku](https://github.com/dawidburcon/headhouse/assets/120659342/b9ab9160-7abc-4b5e-83a8-bc7abf97fbce)

Expenses category types.

![typy_wydatkow](https://github.com/dawidburcon/headhouse/assets/120659342/5f36e233-ef77-4bc5-ad7c-13fa4980f0b6)

Editing an existing expense.
![edycja_wyadtku](https://github.com/dawidburcon/headhouse/assets/120659342/38980f80-c10f-4fb3-b8be-b9790e1bb80a)

Deleting expense.
![usuwanie_wydatku](https://github.com/dawidburcon/headhouse/assets/120659342/bc38effc-f444-4372-8afa-d7b22f0ab7bc)

When a set budget is exceeded, a relevant notification will appear.
![Bez tytułu](https://github.com/dawidburcon/headhouse/assets/120659342/17bedebe-a0e8-4aca-a13e-010b180f3352)










