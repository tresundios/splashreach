# WordPress ReadMe

Semantic Personal Publishing Platform

## First Things First

Welcome. WordPress is a very special project to me. Every developer and contributor adds something unique to the mix, and together we create something beautiful that I am proud to be a part of. Thousands of hours have gone into WordPress, and we are dedicated to making it better every day. Thank you for making it part of your world.

— Matt Mullenweg

## Installation: Famous 5-minute install

1. Unzip the package in an empty directory and upload everything.
2. Open `wp-admin/install.php` in your browser. It will take you through the process to set up a `wp-config.php` file with your database connection details.
   1. If this does not work on your host, open `wp-config-sample.php` and fill in your database details.
   2. Save the file as `wp-config.php` and upload it.
   3. Open `wp-admin/install.php` in your browser.
3. Once configuration is set, the installer creates the required tables.
4. If you did not set a password, note the generated password. If you did not provide a username, it will be `admin`.
5. Continue to `wp-login.php` and sign in.

## Updating

### Using the Automatic Updater

1. Open `wp-admin/update-core.php` in your browser and follow the instructions.

### Updating Manually

1. Back up files you modified (for example `index.php`).
2. Delete old WordPress files (except your modified files).
3. Upload the new files.
4. Open `/wp-admin/upgrade.php`.

## Migrating from Other Systems

WordPress can import from multiple systems. Install WordPress first, then use `wp-admin/import.php`.

## System Requirements

- PHP **7.4** or greater
- MySQL **5.5.5** or greater

### Recommendations

- PHP **8.3** or greater
- MySQL **8.0** or greater, or MariaDB **10.11** or greater
- Apache `mod_rewrite`
- HTTPS support

## Online Resources

- [HelpHub](https://wordpress.org/documentation/)
- [The WordPress Blog](https://wordpress.org/news/)
- [WordPress Planet](https://planet.wordpress.org/)
- [WordPress Support Forums](https://wordpress.org/support/forums/)
- [WordPress IRC](https://web.libera.chat/#wordpress)

## Final Notes

- Suggestions, ideas, comments, and bug reports: [Support Forums](https://wordpress.org/support/forums/)
- Developers: [Plugin Developer Handbook](https://developer.wordpress.org/plugins/)

## Share the Love

WordPress has no multi-million dollar marketing campaign or celebrity sponsors, but it does have its community. If you enjoy WordPress, tell a friend or help someone else get started.

## License

WordPress is free software, released under the GPLv2 or later. See [license.txt](/Volumes/cliss/repotresundios/splashreach.com/license.txt).
