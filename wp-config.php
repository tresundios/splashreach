touch<?php
/**
 * The base configuration for WordPress
 *
 * The wp-config.php creation script uses this file during the installation.
 * You don't have to use the website, you can copy this file to "wp-config.php"
 * and fill in the values.
 *
 * This file contains the following configurations:
 *
 * * Database settings
 * * Secret keys
 * * Database table prefix
 * * ABSPATH
 *
 * @link https://developer.wordpress.org/advanced-administration/wordpress/wp-config/
 *
 * @package WordPress
 */

// ** Database settings - You can get this info from your web host ** //
/** The name of the database for WordPress */
define( 'DB_NAME', 'tresundi_splashreach' );

/** Database username */
define( 'DB_USER', 'tresundi_splashreach' );

/** Database password */
define( 'DB_PASSWORD', 'MEXvM2rajHRek2NsJe4A' );

/** Database hostname */
define( 'DB_HOST', 'localhost' );

/** Database charset to use in creating database tables. */
define( 'DB_CHARSET', 'utf8mb4' );

/** The database collate type. Don't change this if in doubt. */
define( 'DB_COLLATE', '' );

/**#@+
 * Authentication unique keys and salts.
 *
 * Change these to different unique phrases! You can generate these using
 * the {@link https://api.wordpress.org/secret-key/1.1/salt/ WordPress.org secret-key service}.
 *
 * You can change these at any point in time to invalidate all existing cookies.
 * This will force all users to have to log in again.
 *
 * @since 2.6.0
 */
define( 'AUTH_KEY',         '982yNRiBGOpZjF-X_xXfspfkUUPfw8VQYoqXurWkH-7h8FzhhP90bdrdKxRV9FiqeZAgtqJMAgayDAJQvwgikg' );
define( 'SECURE_AUTH_KEY',  '67-c94UNcYtXvQjrc4Bs68KLHeZ-f1IrtoTeULZdIswaBCX-1DT2s46ko9FIPtaTMuqMsrGajazEX_3_20njuQ' );
define( 'LOGGED_IN_KEY',    '4iUPMImfcrfCC5UFP1rUf73qv2Be1nFimKPB_pOOFM_q-FuHDHisBGddrgbUgblpycjYBgUMWfqjwYcdRFXY2A' );
define( 'NONCE_KEY',        'MGlL1xqLqKXHU4zZDo5BsnYL1u4IgeOYH50YKIpQa_fT0cCl1Xs6iwnRbbffWB-mv7gyYr-WYWi8jiface8oww' );
define( 'AUTH_SALT',        'pBP2QFFBjKy6_aZDCPzNuBqjChvj8_DiweWWVa8eWrBHFDRC9U83bYACOh7bFlgdmJM9uaDuxXEdqLCXdUb_6w' );
define( 'SECURE_AUTH_SALT', '_0yYxzNNRlMxq63ektK4ABbtvdWY586Rnr4FdYx3zCYVsw5fZaV8ah6b1tYIu7jz_KtUhtW2iKGB-0jsJM0_Fw' );
define( 'LOGGED_IN_SALT',   'KOK7-UCkOc8UDvLLiGTxntVtKonDs7PPjwcC49wMXLNjLquErkoOv24eudbmP7Cx6IWIcFQDslg2_t-GPVAxwQ' );
define( 'NONCE_SALT',       'ak7AQbfMwfucrgL-cA_PhNva6lAYtfVmRPq9nTBdpuUYvg66zB2rayoXfeZ6Tu93UfkhXm46vSH4t4tzQqvsBg' );

/**#@-*/

/**
 * WordPress database table prefix.
 *
 * You can have multiple installations in one database if you give each
 * a unique prefix. Only numbers, letters, and underscores please!
 *
 * At the installation time, database tables are created with the specified prefix.
 * Changing this value after WordPress is installed will make your site think
 * it has not been installed.
 *
 * @link https://developer.wordpress.org/advanced-administration/wordpress/wp-config/#table-prefix
 */
$table_prefix = 'wp_';

/**
 * For developers: WordPress debugging mode.
 *
 * Change this to true to enable the display of notices during development.
 * It is strongly recommended that plugin and theme developers use WP_DEBUG
 * in their development environments.
 *
 * For information on other constants that can be used for debugging,
 * visit the documentation.
 *
 * @link https://developer.wordpress.org/advanced-administration/debug/debug-wordpress/
 */
define( 'WP_DEBUG', false );

/* Add any custom values between this line and the "stop editing" line. */



/* That's all, stop editing! Happy publishing. */

/** Absolute path to the WordPress directory. */
if ( ! defined( 'ABSPATH' ) ) {
	define( 'ABSPATH', __DIR__ . '/' );
}

/** Sets up WordPress vars and included files. */
require_once ABSPATH . 'wp-settings.php';
