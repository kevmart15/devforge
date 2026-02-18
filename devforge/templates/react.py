"""React + TypeScript + Vite template."""

from pathlib import Path
from ..utils import write_file, info


def scaffold_react(name: str, base_path: Path) -> None:
    """Scaffold a React + TypeScript + Vite project."""
    root = base_path / name
    info(f"Scaffolding React project: [bold]{name}[/bold]")

    write_file(root / "package.json", f'''{{
  "name": "{name}",
  "private": true,
  "version": "0.1.0",
  "type": "module",
  "scripts": {{
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext ts,tsx"
  }},
  "dependencies": {{
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.22.0",
    "axios": "^1.6.7"
  }},
  "devDependencies": {{
    "@types/react": "^18.2.55",
    "@types/react-dom": "^18.2.19",
    "@vitejs/plugin-react": "^4.2.1",
    "autoprefixer": "^10.4.17",
    "postcss": "^8.4.35",
    "tailwindcss": "^3.4.1",
    "typescript": "^5.2.2",
    "vite": "^5.1.0"
  }}
}}
''')

    write_file(root / "tsconfig.json", '''{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"],
  "references": [{ "path": "./tsconfig.node.json" }]
}
''')

    write_file(root / "tsconfig.node.json", '''{
  "compilerOptions": {
    "composite": true,
    "skipLibCheck": true,
    "module": "ESNext",
    "moduleResolution": "bundler",
    "allowSyntheticDefaultImports": true
  },
  "include": ["vite.config.ts"]
}
''')

    write_file(root / "vite.config.ts", '''import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
});
''')

    write_file(root / "tailwind.config.js", '''/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: { extend: {} },
  plugins: [],
};
''')

    write_file(root / "postcss.config.js", '''export default {
  plugins: { tailwindcss: {}, autoprefixer: {} },
};
''')

    write_file(root / "index.html", f'''<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{name}</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
''')

    write_file(root / "src" / "main.tsx", '''import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App.tsx";
import "./index.css";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
''')

    write_file(root / "src" / "App.tsx", f'''export default function App() {{
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center">
      <div className="text-center">
        <h1 className="text-4xl font-bold text-gray-900">{name}</h1>
        <p className="text-gray-500 mt-2">Built with React + TypeScript + Vite</p>
      </div>
    </div>
  );
}}
''')

    write_file(root / "src" / "index.css", '''@tailwind base;
@tailwind components;
@tailwind utilities;
''')

    write_file(root / ".gitignore", '''node_modules/
dist/
.env
.env.local
*.log
''')

    write_file(root / "README.md", f'''# {name}

A React + TypeScript application bootstrapped with DevForge.

## Getting Started

```bash
npm install
npm run dev
```

## Tech Stack

- React 18
- TypeScript
- Vite
- Tailwind CSS
- React Router
- Axios
''')
