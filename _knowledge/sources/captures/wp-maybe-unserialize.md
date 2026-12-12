fetched 2026-12-09 03:59  by the knowledge lane from https://developer.wordpress.org/reference/functions/maybe_unserialize/  (the capture was committed 2026-12-07 with no fetch time recorded; the page text is unchanged; no class row anchors this capture)

[1] maybe_unserialize( string $data ): mixed — developer.wordpress.org
https://developer.wordpress.org/reference/functions/maybe_unserialize/

Title: maybe_unserialize
Published: April 25, 2014
Last modified: August 20, 2026

---

# maybe_unserialize( string $data ): mixed

## In this article

- Parameters
- Return
- More Information
- Source
- Related
- Changelog

Unserializes data only if it was serialized.

## 󠀁 Parameters󠁿

`$data` stringrequired

Data that might be unserialized.

## 󠀁 Return󠁿

mixed Unserialized data can be any type.

## 󠀁 More Information󠁿

Data might need to be `serialized` to allow it to be successfully stored and retrieved
from a database in a form that PHP can understand.

## 󠀁 Source󠁿

```
```php
function maybe_unserialize( $data ) {
	if ( is_serialized( $data ) ) { // Don't attempt to unserialize data that wasn't serialized going in.
		return @unserialize( trim( $data ) );
	}

	return $data;
}
```

```

View all references
View on Trac
View on GitHub

## 󠀁 Related󠁿

| Uses | Description |
| is_serialized()`wp-includes/functions.php` |

Checks value to find if it was serialized.

|

| Used by | Description |
| wp_prime_network_option_caches()`wp-includes/option.php` |

Primes specific network options into the cache with a single database query.

|
| get_metadata_raw()`wp-includes/meta.php` |

Retrieves raw metadata value for the specified object.

|
| wp_user_personal_data_exporter()`wp-includes/user.php` |

Finds and exports personal data associated with an email address from the user and user_meta table.

|
| WP_Customize_Manager::import_theme_starter_content()`wp-includes/class-wp-customize-manager.php` |

Imports theme starter content into the customized state.

|
| get_network_option()`wp-includes/option.php` |

Retrieves a network’s option value based on the option name.

|
| _list_meta_row()`wp-admin/includes/template.php` |

Outputs a single row of public meta data in the Custom Fields meta box.

|
| get_option()`wp-includes/option.php` |

Retrieves an option value based on an option name.

|
| count_users()`wp-includes/user.php` |

Counts number of users who have each of the user roles.

|
| wpmu_activate_signup()`wp-includes/ms-functions.php` |

Activates a signup.

|
| get_metadata_by_mid()`wp-includes/meta.php` |

Retrieves metadata by meta ID.

|

Show 5 more
Show less

## 󠀁 Changelog󠁿

| Version | Description |
| 2.0.0 | Introduced. |

## User Contributed Notes

You must log in
before being able to contribute a note or feedback.
