// Configuração flat compatível com ESLint v9+
module.exports = [
	// Ignorar arquivos/pastas comuns
	{
		ignores: ["node_modules/**", "dist/**", "*.min.js"]
	},
	// Regras e opções para arquivos JS
	{
		files: ["**/*.js"],
		languageOptions: {
			ecmaVersion: 2021,
			sourceType: "module",
			globals: {
				window: "readonly",
				document: "readonly",
				localStorage: "readonly",
				navigator: "readonly"
			}
		},
		rules: {
			"no-unused-vars": ["warn", { "argsIgnorePattern": "^_" }],
			"no-undef": "error",
			"no-console": "off"
		}
	}
];
