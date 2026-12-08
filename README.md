# ⚽ SoftUni Cup Advanced

**SoftUni Cup Advanced** is a football tournament management web application developed using Python and Django.

*Built for the love of football.*

The application allows users to manage football teams, players and matches, track results, view automatically calculated tournament standings and share tournament photographs. The Advanced edition extends the original Django Basics project with authentication, role-based authorization, a REST API, asynchronous email notifications, automated tests and secure cloud deployment.

**Live demo:** [https://13.62.60.108/](https://13.62.60.108/)

## Table of Contents

- [About the Project](#about-the-project)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Features and Functionality](#features-and-functionality)
- [REST API](#rest-api)
- [Testing](#testing)
- [Production Deployment](#production-deployment)
- [Advanced Features Beyond the Course Curriculum](#advanced-features-beyond-the-course-curriculum)
- [Author and Credits](#author-and-credits)
- [License](#license)
- [Live Demo](#live-demo-and-screenshots)

## About the Project

The goal of SoftUni Cup is to provide a simple and intuitive way to organize a football tournament. Users can register teams and players, schedule matches, record results and follow team performance through an automatically calculated standings table.

The project was originally developed for the Django Basics course at SoftUni and subsequently extended for the Django Advanced course. The Advanced edition focuses on a multi-user environment where visitors, coaches and tournament staff have different responsibilities and access rights. It also provides a shared photo gallery and a public API for accessing tournament information.

## Technologies Used

| Technology | Purpose |
| --- | --- |
| Python 3.14 | Application programming language |
| Django 6.1.3 | Web framework, ORM, authentication and administration |
| Django REST Framework 3.18.3 | REST API |
| PostgreSQL 18 | Relational database in Docker |
| Celery | Background task processing |
| Redis 7 | Celery message broker |
| Gmail SMTP | Welcome email delivery |
| Pillow | Image handling |
| Model Bakery | Automated test data generation |
| python-dotenv | Environment configuration |
| HTML, CSS, Bootstrap 5 | Responsive user interface |
| Gunicorn | Production WSGI server |
| Nginx | Reverse proxy, static/media serving and TLS termination |
| Docker and Docker Compose | Containerized environments |
| AWS EC2, Ubuntu 24.04 LTS | Cloud hosting |
| Let's Encrypt and Certbot | Trusted TLS certificates and automated renewal |

Exact Python dependency versions are listed in `requirements.txt`.

## Project Structure

The following is a simplified overview of the main project directories and configuration files (generated files and individual modules are omitted).

```text
SoftUniCupAdvanced/
├── accounts/                 # Custom user model, authentication, profiles, email tasks
├── api/                      # REST API views, serializers and URLs
├── common/                   # Shared functionality, validators, mixins, template tags
├── gallery/                  # Photo gallery and photo tagging
├── games/                    # Match management, results and standings
├── players/                  # Player management
├── teams/                    # Team management
├── softunicupadvanced/       # Django settings, root URLs, WSGI and Celery configuration
├── templates/                # Page templates, shared layout and partials
├── tests/                    # Automated tests
├── static/                   # CSS and other static assets
├── nginx/
│   ├── nginx.conf            # Local HTTP configuration
│   └── nginx.prod.conf       # Production HTTPS configuration
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── docker-compose.prod.yml
├── .dockerignore
├── .gitignore
├── .env.template
└── README.md
```

Uploaded media and collected static files are stored separately from source code. Docker uses persistent volumes for PostgreSQL, Redis, media and collected static files.

### Database Models and Relationships

The project contains five main models: `Team`, `Player`, `Game`, `Photo` and `SoftUniCupUser`.

- A team can have multiple players; each player belongs to one team.
- A game references a host team and a guest team.
- A photo can tag multiple players and multiple teams through two many-to-many relationships and may optionally reference a game.
- Teams and photos have user ownership relationships. Player ownership is determined through the player's team.
- `SoftUniCupUser` extends Django's `AbstractUser` and includes a requested tournament role.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Alisa2231/SoftUniCupAdvanced.git
cd SoftUniCupAdvanced
```

### 2. Environment variables

Use `.env.template` as the configuration reference. Create a private `.env` for traditional local development or `.env.docker` for Docker.

| Variable | Local example / purpose                                              |
| --- |----------------------------------------------------------------------|
| `SECRET_KEY` | Unique Django secret key                                             |
| `DEBUG` | `True` for local development; `False` in production                  |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1` locally; public IP in production               |
| `DB_NAME` | `softunicup`                                                         |
| `DB_USER` | `postgres`                                                           |
| `DB_PASS` | Your own database password                                           |
| `DB_HOST` | `127.0.0.1` locally; `db` in Docker                                  |
| `DB_PORT` | `5432`                                                               |
| `CELERY_BROKER_URL` | `redis://127.0.0.1:6379/0` locally; `redis://redis:6379/0` in Docker |
| `EMAIL_BACKEND` | `django.core.mail.backends.smtp.EmailBackend`                        |
| `EMAIL_HOST` | `smtp.gmail.com`                                                     |
| `EMAIL_PORT` | `587`                                                                |
| `EMAIL_USE_TLS` | `True`                                                               |
| `EMAIL_HOST_USER` | Your SMTP account                                                    |
| `EMAIL_HOST_PASSWORD` | Your SMTP app password                                               |
| `DEFAULT_FROM_EMAIL` | Your configured sender address                                       |
| `HTTPS_ENABLED` | `False` locally; `True` in HTTPS production                          |

Generate your own secret key and database password. Gmail SMTP requires a configured account and an app password where supported. SMTP credentials are required for actual welcome email delivery, not for browsing tournament pages.

### Option A — Docker

Prerequisites: Docker Engine or Docker Desktop with Docker Compose v2.

Create `.env.docker` using the variables above, with `DB_HOST=db`, `CELERY_BROKER_URL=redis://redis:6379/0` and `HTTPS_ENABLED=False`.

```bash
docker compose --env-file .env.docker up -d --build
docker compose --env-file .env.docker exec web python manage.py migrate
docker compose --env-file .env.docker exec web python manage.py collectstatic --noinput
docker compose --env-file .env.docker exec web python manage.py createsuperuser
```

Open [http://localhost/](http://localhost/) and configure the permission groups as described below before registering users.

The Compose configuration starts five services: Django/Gunicorn (`web`), PostgreSQL (`db`), Redis (`redis`), the Celery worker (`celery`) and Nginx (`nginx`).

To stop the environment without deleting persistent data:

```bash
docker compose --env-file .env.docker down
```

Do not add `-v` unless you intend to delete the persistent volumes and their data.

### Option B — Traditional local development

Prerequisites: Python 3.14, a running PostgreSQL server and a running Redis instance. Create a PostgreSQL database and user matching your `.env` configuration.

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies, migrate the database and create an administrator:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Use `DEBUG=True` for local development and configure the permission groups before registering users.

Start the Celery worker in a separate terminal with the same virtual environment and configuration.

Windows:

```bash
celery -A softunicupadvanced worker --loglevel=info --pool=solo
```

Linux/macOS:

```bash
celery -A softunicupadvanced worker --loglevel=info
```

If Redis is not installed locally, it can be started using Docker:

```bash
docker run -d --name softunicup-redis -p 127.0.0.1:6379:6379 redis:7-alpine
```

### Initial permission group setup (both installation options)

After migrations, sign in to `/admin/` with your newly created superuser. Under **Authentication and Authorization → Groups**, create the following groups with the exact names shown.

| Model | Guests | Coaches | Staff |
| --- | --- | --- | --- |
| Photo | Add, Change, Delete, View | Add, Change, Delete, View | Add, Change, Delete, View |
| Team | View | Add, Change, Delete, View | Add, Change, Delete, View |
| Player | View | Add, Change, Delete, View | Add, Change, Delete, View |
| Game | View | View | Add, Change, Delete, View |
| Total | 7 | 13 | 16 |

New registrations automatically join `Guests`. The requested role is informational and does not grant elevated permissions. To promote a user, an administrator replaces their Guests membership with Coaches or Staff. Tournament Staff is an application group, not Django's administrative `is_staff` flag. Demo users must not be superusers or have administrative access.

No initial tournament records are required for a fresh local installation. The live deployment already contains demonstration data.

## Usage

### Live demonstration accounts

The deployed application contains three demonstration accounts for testing the different access levels.

| Username | Password                          | Group |
| --- |-----------------------------------| --- |
| `demo_guest` | **5ecurePa55w0rdF0rGue5tAcc0unt** | Guests |
| `demo_coach` | **5ecurePa55w0rdF0rC0achAcc0unt** | Coaches |
| `demo_staff` | **5ecurePa55w0rdF0r5taffAcc0unt** | Staff |

These accounts are intended exclusively for demonstration and evaluation. Please use the existing sample data responsibly and avoid deleting records unnecessarily. Administrator and infrastructure credentials are not published.

### Example workflow

1. Browse the public home page, teams, players, games, standings and gallery without logging in.
2. Register an account, select a requested role and receive a welcome email. The account initially receives Guest permissions.
3. Sign in as a Coach to register a team from the home page or Teams page. Each team has a personalized page listing its players and upcoming and finished games.
4. Add players from the team's page. A Coach can manage their own teams and associated players, but cannot modify another owner's teams or players.
5. Sign in as tournament Staff to schedule games, enter final scores and correct results.
6. Open Standings to see automatically updated rankings.
7. Upload gallery photos and optionally tag teams, players and a game. Guests and Coaches can edit or delete their own photos; Staff can manage all photos.
8. Open your private profile to view or update your account information.

## Features and Functionality

- **Teams:** Create, view, edit and delete football teams, with logos, coach information and personalized team pages.
- **Players:** Register and manage players associated with teams, including player photographs and positions.
- **Games:** Schedule matches, view details, update upcoming matches, record final scores, correct results and delete games.
- **Standings:** Automatically calculate played, won, drawn and lost matches, goals scored and conceded, goal difference and points from finished games. Rankings are ordered by points and goal difference.
- **Gallery:** Upload photos, tag multiple players and teams and optionally associate a game. Ownership controls protect editing and deletion.
- **Accounts:** Custom user model, registration, login, POST-based logout, private profile and profile editing.
- **Authorization:** Three permission groups, login and permission checks, object-level ownership restrictions and role-aware navigation.
- **Forms and validation:** Custom labels, placeholders, validation messages, model constraints, a 10 MB image upload limit, deletion confirmations and disabled team fields in both final-score forms.
- **Templates:** Shared base layout and partials, custom permission template tag and goal-difference filter, responsive styling and custom 403, 404 and 500 pages.
- **Asynchronous tasks:** Celery processes welcome emails using Redis and SMTP outside the registration request.
- **REST API:** Public read-only tournament data through Django REST Framework.
- **Security:** Environment-based secrets, Django CSRF protection, ORM queries, template autoescaping, permission and ownership checks, secure production cookies and HTTPS.

### Access control overview

| Action | Anonymous | Guest | Coach | Staff |
| --- | --- | --- | --- | --- |
| Browse tournament and gallery | Yes | Yes | Yes | Yes |
| Access own profile | No | Yes | Yes | Yes |
| Upload photos | No | Yes | Yes | Yes |
| Edit/delete photos | No | Own | Own | All |
| Create teams | No | No | Yes | Yes |
| Edit/delete teams and manage players | No | No | Own teams | All |
| Manage games and results | No | No | No | Yes |

Server-side checks enforce access restrictions even when a user attempts to visit a protected URL directly.

## REST API

The API is implemented in a separate Django application using Django REST Framework serializers and class-based list views. All listed endpoints allow anonymous read access and do not support write operations.

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | [/api/teams/](https://13.62.60.108/api/teams/) | Teams |
| GET | [/api/players/](https://13.62.60.108/api/players/) | Players with nested team information |
| GET | [/api/games/](https://13.62.60.108/api/games/) | Games with nested host and guest teams |
| GET | [/api/photos/](https://13.62.60.108/api/photos/) | Photos with related players, teams and game information |


The endpoints can be explored through the Developer API links in the website footer.

## Testing

The project includes 18 automated tests covering model behavior, validation, team views, permissions and ownership restrictions. Django's test framework and Model Bakery are used to create isolated test data.

Traditional local environment:

```bash
python manage.py test -v 2
```

Docker environment:

```bash
docker compose --env-file .env.docker exec web python manage.py test -v 2
```

All 18 tests passed in both the traditional local and local Docker environments. The test database user must have permission to create a test database. Do not run destructive manual tests against shared demonstration records.

### Manual testing scenarios

- Register a user and verify Guest assignment and welcome email delivery.
- Verify login, logout and private profile access.
- Compare Guest, Coach and Staff access to protected operations, including direct URL access.
- Create a team and player, validate incorrect input and verify ownership restrictions.
- Schedule and finish a game, correct its result and verify standings.
- Upload a photo, add tags and check image size validation and ownership.
- Verify public API GET requests and rejection of unsupported write methods.
- Verify HTTPS, HTTP redirection, static styling and uploaded media in production.

Production registration and SMTP delivery were successfully verified with all three demonstration accounts.

## Production Deployment

The application is deployed on an AWS EC2 instance running Ubuntu 24.04 LTS, using an Elastic IP address and Docker Compose.

```text
Browser ── HTTPS ── Nginx ── Gunicorn / Django ── PostgreSQL
                              │
                              └── Redis ── Celery ── Gmail SMTP
```

Nginx serves static files and uploaded media from shared volumes. PostgreSQL and Redis are accessible only within the Docker network, not through public host ports. The AWS security group allows public HTTP and HTTPS and restricts SSH access.

### Deployment configuration

`docker-compose.prod.yml` is a standalone production configuration, not an override of the local Compose file. It uses `nginx/nginx.prod.conf`, publishes ports 80 and 443 and mounts the host's Certbot webroot and certificate directory read-only.

For an initial deployment, install Docker and Compose on the server, clone the repository, create a private production `.env.docker` with `DEBUG=False`, the public IP in `ALLOWED_HOSTS`, and Docker service hostnames. Configure the AWS security group and obtain the TLS certificate before starting the final HTTPS Nginx configuration. The production Nginx file references the deployed Elastic IP and its certificate paths; adapt those references for a different host.

The initial certificate bootstrap uses an HTTP-only Nginx configuration serving `/.well-known/acme-challenge/` from `/var/www/certbot`. Once the challenge is reachable publicly, install a Certbot version supporting IP certificates and request the short-lived certificate on the host:

```bash
sudo /snap/bin/certbot certonly --preferred-profile shortlived --webroot --webroot-path /var/www/certbot --ip-address 13.62.60.108
```

Use your own public IP for a separate deployment. Activate the final HTTPS Nginx configuration and set `HTTPS_ENABLED=True` only once HTTPS is available.

With the certificate and production environment configured, the deployment commands are:

```bash
docker compose --env-file .env.docker -f docker-compose.prod.yml config --quiet
docker compose --env-file .env.docker -f docker-compose.prod.yml up -d --build
docker compose --env-file .env.docker -f docker-compose.prod.yml exec web python manage.py migrate
docker compose --env-file .env.docker -f docker-compose.prod.yml exec web python manage.py collectstatic --noinput
docker compose --env-file .env.docker -f docker-compose.prod.yml restart nginx
```

On a fresh database, also create a superuser and configure the three permission groups using the installation instructions above. For subsequent deployments, pull the updated repository before rebuilding. Preserve the existing persistent volumes and private environment file.

### HTTPS and certificate renewal

The live website uses a trusted Let's Encrypt certificate issued directly for its public IP address. Nginx terminates TLS, redirects ordinary HTTP requests to HTTPS and preserves the HTTP ACME challenge location for renewals. Django recognizes the forwarded HTTPS protocol and enables secure session and CSRF cookies through environment-dependent settings.

Certbot's host-level `snap.certbot.renew.timer` schedules automatic renewal checks. The host-level executable deployment hook `/etc/letsencrypt/renewal-hooks/deploy/reload-nginx.sh` changes to the production project directory, validates the container's Nginx configuration and reloads Nginx after successful renewal. This hook is configured on the server rather than included in the application image.

The hook uses these commands from the production project directory:

```bash
docker compose --env-file .env.docker -f docker-compose.prod.yml exec -T nginx nginx -t
docker compose --env-file .env.docker -f docker-compose.prod.yml exec -T nginx nginx -s reload
```

The manual hook test and the following simulated renewal completed successfully:

```bash
sudo /snap/bin/certbot renew --dry-run --run-deploy-hooks
```

The certificate is short-lived (approximately 160 hours). The automated renewal mechanism has been tested; an actual scheduled production renewal had not yet occurred at the time of this documentation. The server and public validation endpoint must remain available for future renewals.

## Advanced Features Beyond the Course Curriculum

In addition to the required Django Advanced functionality, the project incorporates the following implementation and deployment extensions. This section distinguishes the additional engineering work from the core course requirements, rather than treating mandatory features alone as optional enhancements.

| Extension | Implementation and benefit |
| --- | --- |
| Trusted HTTPS without a domain name | Let's Encrypt short-lived IP-address certificate, Nginx TLS termination and HTTP-to-HTTPS redirection. |
| Automated certificate lifecycle | Host-level Certbot renewal timer and deployment hook that validates and reloads containerized Nginx. Successful renewal simulation with hook execution. |
| Integrated cloud deployment of asynchronous services | Five-service Docker architecture combining Django/Gunicorn, PostgreSQL, Redis, Celery and Nginx on AWS EC2. |
| Separate local and production environments | Independent Compose and Nginx configurations, with environment-controlled HTTPS behavior and no need to change application code between environments. |
| Non-root application containers | Dedicated unprivileged application user in the Docker image, reducing application process privileges. |
| Service readiness and persistence | PostgreSQL health check, service dependency conditions, restart policies and persistent volumes for database, broker, media and static assets. |
| Transaction-aware asynchronous registration | Welcome email dispatch is registered through `transaction.on_commit()` so it is queued only after the user and group membership are committed. A robust callback prevents a broker publication exception from undoing the successful registration response; it does not guarantee eventual delivery. |
| Real SMTP integration | Actual Gmail SMTP delivery from the Celery worker, verified in local Docker and production. All three production demonstration registrations received welcome emails. |

The most substantial deployment extensions are the trusted IP-address HTTPS setup, automated certificate renewal with container reload, and the integration of Redis and Celery into the production container architecture.

## Author and Credits

Developed by **Asya Nikolova**, a proud football mom, as a Django Advanced project for the Django Advanced course at **SoftUni**.

Built for the love of football.

## License

This project was created for educational purposes. No additional open-source license is asserted in this README.

## Live Demo

**[Visit SoftUni Cup Advanced](https://13.62.60.108/)**

The live application contains populated teams, players, upcoming and finished games, standings and a tagged photo gallery, together with the three demonstration accounts described in the Usage section.
