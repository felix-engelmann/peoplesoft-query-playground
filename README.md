# Peoplesoft postgres query playground

## start postgres

   podman compose up -d

## migrate

    python manage.py migrate

## populate with fake date

    python manage.py populate

## run queries

    psql "postgresql://postgres:postgres@localhost:5432/mydb" < rownumber.sql 