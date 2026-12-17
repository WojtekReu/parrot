#!/usr/bin/env bash

# Read .env and connect to database
source .env

PGPASSWORD=$POSTGRES_PASSWORD psql -h $POSTGRES_HOST -U $POSTGRES_USER -d $POSTGRES_DBNAME
