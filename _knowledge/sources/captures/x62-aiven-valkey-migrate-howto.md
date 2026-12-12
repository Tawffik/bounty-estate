fetched 2026-12-07 16:22  by the harness lane from https://aiven.io/docs/products/valkey/howto/migrate-redis-aiven-cli

[1] Migrate from Redis®* to Aiven for Valkey™ using the CLI | Aiven docs — aiven.io
https://aiven.io/docs/products/valkey/howto/migrate-redis-aiven-cli

Migrate from Redis®* to Aiven for Valkey™ using the CLI | Aiven docs

# Migrate from Redis®* to Aiven for Valkey™ using the CLI 

Move your data from a source, standalone Redis®* data store to an Aiven-managed Valkey™ service. The migration process first attempts to use the `replication` method, and if it fails, it switches to `scan`.

Create an Aiven for Valkey service and migrate data from AWS ElastiCache Redis. The Aiven project name is `test`, and the service name for the target Aiven for Valkey is `valkey`.

Limitations

- Migrating from Google Cloud Memorystore for Redis is not supported.
- Migrating into a target service that uses Valkey clustering is not supported.
- Source Redis version must be equal to or lower than: 

- Redis version 7.2
- Target Aiven for Valkey version

## Prerequisites​

- A target Aiven for Valkey service.
- The hostname, port, and password of the source Redis service.
- The source Redis service secured with SSL, which is the default for migration.
- Publicly accessible source Redis service or a service with a VPC peering between the private networks. The migration process requires VPC ID and the cloud name.

note

AWS ElastiCache for Redis instances cannot have public IP addresses and require project VPC and peering connection.

## Create a service and perform the migration​

1. Check the Aiven configuration options and connection details

- To view Aiven configuration options, enter:

avn service types -v 

... 

Service type 'valkey' options: 

... 

Remove migration 

 => --remove-option migration 

Hostname or IP address of the server where to migrate data from 

 => -c migration.host=< string> 

Password for authentication with the server where to migrate data from 

 => -c migration.password=< string> 

Port number of the server where to migrate data from 

 => -c migration.port=< integer> 

The server where to migrate data from is secured with SSL 

 => -c migration.ssl=< boolean> (default= True) 

User name for authentication with the server where to migrate data from 

 => -c migration.username=< string> 
- For the VPC information, enter:

avn vpc list --project test 

PROJECT_VPC_ID CLOUD_NAME ... 

==================================== ============= 

40ddf681-0e89-4bce-bd89-25e246047731 aws-eu-west-1 

note

Note the hostname, port, and password of the source Redis service, as well as the VPC ID and cloud name. You need these details to complete the migration.
2. Create the Aiven for Valkey service and start the migration. If you do not have a service already, create one with:

avn service create --project test -t valkey -p hobbyist --cloud aws-eu-west-1 --project-vpc-id 40ddf681-0e89-4bce-bd89-25e246047731 -c migration.host="master.jappja-redis.kdrxxz.euw1.cache.amazonaws.com" -c migration.port= 6379 -c migration.password=< password> valkey 

tip

You can skip specifying the project-vpc-id and cloud if the source Redis server is publicly accessible.
3. Check the migration status:

avn service migration-status --project test valkey 

STATUS METHOD ERROR 

====== ====== ===== 

done scan null 

note

Status can be one of `done`, `failed` or `running`. In case of failure, the error contains the error message:

avn service migration-status --project test valkey 

STATUS METHOD ERROR 

====== ====== ================ 

failed scan invalid password 

## Migrate to an existing Aiven for Valkey service​

To update an existing service, run:

avn service update --project test -c migration.host="master.jappja-redis.kdrxxz.euw1.cache.amazonaws.com" -c migration.port= 6379 -c migration.password=< password> redis 

## Remove migration from configuration​

Migration is one-time operation. Once completed and the status is `done`, you cannot restart the same migration. To perform the migration again, first remove the existing configuration and reconfigure the settings to initiate a new migration:

avn service update --project test --remove-option migration valkey 

- Prerequisites
- Create a service and perform the migration
- Migrate to an existing Aiven for Valkey service
- Remove migration from configuration
