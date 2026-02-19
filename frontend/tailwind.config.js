/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                rift: {
                    dark: '#0a0a0f',
                    card: '#13131f',
                    border: '#2a2a35',
                    primary: '#6d28d9',
                    secondary: '#3b82f6',
                    success: '#10b981',
                    error: '#ef4444',
                    warning: '#f59e0b',
                }
            },
            fontFamily: {
                sans: ['Inter', 'sans-serif'],
            }
        },
    },
    plugins: [],
}
