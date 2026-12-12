fetched 2026-12-07 16:22  by the harness lane from https://aiven.io/docs/products/valkey/reference/advanced-params.md

[1] Advanced parameters for Aiven for Valkey™ — aiven.io
https://aiven.io/docs/products/valkey/reference/advanced-params.md

> For the complete documentation index, see llms.txt.

# Advanced parameters for Aiven for Valkey™

See the configuration options available for Aiven for Valkey™:

| Parameter |
| --- |
| additional_backup_regions`array` Additional Cloud Regions for Backup Replication |
| backup_hour`integer,null`- max: `23` The hour of day (in UTC) when backup for the service is started. New backup is only started if previous backup has already completed. |
| backup_minute`integer,null`- max: `59` The minute of an hour when backup for the service is started. New backup is only started if previous backup has already completed. |
| ip_filter`array`- default: `0.0.0.0/0,::/0` IP filterAllow incoming connections from CIDR address block, e.g. '10.20.0.0/16' |
| service_log`boolean,null` Service loggingStore logs for the service so that they are available in the HTTP API and console. |
| static_ips`boolean` Use static public IP addresses |
| migration`object,null` Migrate data from existing servermigration.host

string

Hostname or IP address of the server where to migrate data from

migration.port

integer

- min: 1
- max: 65535

Port number of the server where to migrate data from

migration.password

string

Password for authentication with the server where to migrate data from

migration.ssl

boolean

- default: true

The server where to migrate data from is secured with SSL

migration.username

string

User name for authentication with the server where to migrate data from

migration.dbname

string

Database name for bootstrapping the initial connection

migration.ignore_dbs

string

Comma-separated list of databases, which should be ignored during migration (supported by MySQL and PostgreSQL only at the moment)

migration.ignore_roles

string

Comma-separated list of database roles, which should be ignored during migration (supported by PostgreSQL only at the moment)

migration.method

string

The migration method to be used (currently supported only by Redis, Dragonfly, MySQL and PostgreSQL service types) |
| private_access`object` Allow access to selected service ports from private networksprivate_access.prometheus

boolean

Allow clients to connect to prometheus with a DNS name that always resolves to the service's private IP addresses. Only available in certain network locations

private_access.valkey

boolean

Allow clients to connect to valkey with a DNS name that always resolves to the service's private IP addresses. Only available in certain network locations |
| privatelink_access`object` Allow access to selected service components through Privatelinkprivatelink_access.prometheus

boolean

Enable prometheus

privatelink_access.valkey

boolean

Enable valkey |
| public_access`object` Allow access to selected service ports from the public Internetpublic_access.prometheus

boolean

Allow clients to connect to prometheus from the public internet for service nodes that are in a project VPC or another type of private network

public_access.valkey

boolean

Allow clients to connect to valkey from the public internet for service nodes that are in a project VPC or another type of private network |
| recovery_basebackup_name`string` Name of the basebackup to restore in forked service |
| valkey_maxmemory_policy`string,null`- default: `noeviction` Valkey maxmemory-policy |
| valkey_pubsub_client_output_buffer_limit`integer`- min: `32` |

- max: `262144` Set output buffer limit for pub / sub clients in MB. The value is the hard limit, the soft limit is 1/4 of the hard limit. When setting the limit, be mindful of the available memory in the selected service plan. |
| valkey_number_of_databases`integer`- min: `1`
- max: `128` Set number of Valkey databases. Changing this will cause a restart of the Valkey service. |
| shard_count`integer`- min: `1`
- max: `5` Number of shards (primaries) in the Valkey cluster. Required for cluster plans. |
| replicas`integer`- max: `2` Number of replicas per shard in the Valkey cluster. Only applies to cluster plans. |
| valkey_io_threads`integer`- min: `1`
- max: `256` Set Valkey IO thread count. Changing this will cause a restart of the Valkey service. |
| valkey_lfu_log_factor`integer`- max: `100`
- default: `10` Counter logarithm factor for volatile-lfu and allkeys-lfu maxmemory-policies |
| valkey_lfu_decay_time`integer`- min: `1`
- max: `120`
- default: `1` LFU maxmemory-policy counter decay time in minutes |
| valkey_ssl`boolean`- default: `true` Require SSL to access Valkey |
| valkey_timeout`integer`- max: `2073600`
- default: `300` Valkey idle connection timeout in seconds |
| valkey_notify_keyspace_events`string` Set notify-keyspace-events option |
| valkey_persistence`string` Valkey persistenceControls whether Valkey writes RDB dumps to disk. With `rdb`, RDB dumps are written for backups on the backup schedule and, if `frequent_snapshots` is enabled, every 10 minutes so the service can recover recent data after a restart. With `off`, no RDB dumps are written at all: backups and forking are unavailable, `frequent_snapshots` and `backup_hour`/`backup_minute` have no effect, and all data is lost if the service restarts or is powered off. |
| frequent_snapshots`boolean`- default: `true` When enabled, Valkey will create frequent local RDB snapshots. When disabled, Valkey will only take RDB snapshots when a backup is created, based on the backup schedule. This setting is ignored when `valkey_persistence` is set to `off`. |
| valkey_active_expire_effort`integer`- min: `1`
- max: `10`
- default: `1` Active expire effortValkey reclaims expired keys both when accessed and in the background. The background process scans for expired keys to free memory. Increasing the active-expire-effort setting (default 1, max 10) uses more CPU to reclaim expired keys faster, reducing memory usage but potentially increasing latency. |
| valkey_activedefrag`boolean` Enable active memory defragmentation. When enabled, Valkey relocates objects off sparsely-used memory pages to reduce fragmentation and return memory to the operating system. Defragmentation runs on the main thread and consumes CPU, so it may increase latency under load. |
| valkey_active_defrag_ignore_bytes`integer`- min: `1048576`
- max: `1073741824`
- default: `104857600` Active defrag minimum fragmentation wasteMinimum amount of fragmentation waste, in bytes, before active defragmentation starts. Only takes effect when `valkey_activedefrag` is enabled. |
| valkey_active_defrag_threshold_lower`integer`- min: `1`
- max: `100`
- default: `10` Minimum percentage of fragmentation before active defragmentation starts. Only takes effect when `valkey_activedefrag` is enabled. |
| valkey_acl_channels_default`string` Default ACL for pub/sub channels used when a Valkey user is createdDetermines default pub/sub channels' ACL for new users if ACL is not supplied. When this option is not defined, all_channels is assumed to keep backward compatibility. This option doesn't affect Valkey configuration acl-pubsub-default. |
| valkey_version`string,null` Valkey major version |
| service_to_fork_from`string,null` Name of another service to fork from. This has effect only when a new service is being created. |
| project_to_fork_from`string,null` Name of another project to fork a service from. This has effect only when a new service is being created. |
| enable_ipv6`boolean` Enable IPv6Register AAAA DNS records for the service, and allow IPv6 packets to service ports |
