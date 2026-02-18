"""Express + TypeScript template."""

from pathlib import Path
from ..utils import write_file, info


def scaffold_express(name: str, base_path: Path) -> None:
    """Scaffold an Express + TypeScript REST API."""
    root = base_path / name
    info(f"Scaffolding Express API: [bold]{name}[/bold]")

    write_file(root / "package.json", f'''{{
  "name": "{name}",
  "version": "1.0.0",
  "description": "Express + TypeScript REST API",
  "main": "dist/server.js",
  "scripts": {{
    "dev": "ts-node-dev --respawn src/server.ts",
    "build": "tsc",
    "start": "node dist/server.js",
    "test": "jest"
  }},
  "dependencies": {{
    "cors": "^2.8.5",
    "dotenv": "^16.4.1",
    "express": "^4.18.2",
    "helmet": "^7.1.0"
  }},
  "devDependencies": {{
    "@types/cors": "^2.8.17",
    "@types/express": "^4.17.21",
    "@types/node": "^20.11.5",
    "ts-node-dev": "^2.0.0",
    "typescript": "^5.3.3"
  }}
}}
''')

    write_file(root / "tsconfig.json", '''{
  "compilerOptions": {
    "target": "ES2020",
    "module": "commonjs",
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true
  },
  "include": ["src/**/*"],
  "exclude": ["node_modules", "dist"]
}
''')

    write_file(root / ".env", '''PORT=3000
NODE_ENV=development
''')

    write_file(root / "src" / "server.ts", f'''import express from "express";
import cors from "cors";
import helmet from "helmet";
import dotenv from "dotenv";
import {{ router }} from "./routes";

dotenv.config();

const app = express();
const PORT = process.env.PORT || 3000;

app.use(helmet());
app.use(cors());
app.use(express.json());

app.use("/api", router);

app.get("/health", (_, res) => {{
  res.json({{ status: "ok", service: "{name}" }});
}});

app.listen(PORT, () => {{
  console.log(`{name} API running on http://localhost:${{PORT}}`);
}});

export default app;
''')

    write_file(root / "src" / "routes" / "index.ts", '''import { Router } from "express";

export const router = Router();

router.get("/", (_, res) => {
  res.json({ message: "API is running" });
});
''')

    write_file(root / ".gitignore", '''node_modules/
dist/
.env
*.log
''')

    write_file(root / "README.md", f'''# {name}

An Express + TypeScript REST API bootstrapped with DevForge.

## Getting Started

```bash
npm install
npm run dev
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | /health | Health check |
| GET | /api | API status |
''')
