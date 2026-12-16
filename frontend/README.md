# Admin Iluminaria — Frontend

React + TypeScript + Vite application organized with a feature-based architecture.

## Directory Structure

```text
src/
├── app/          # App shell, providers, and router
├── components/   # Shared UI, layout, and error boundary components
├── config/       # Environment and app configuration
├── features/     # Domain modules (clients, products, sales, locations, references, dashboard)
├── hooks/        # Shared custom hooks
├── lib/          # API client and third-party library setup
├── types/        # Shared TypeScript types
└── utils/        # Pure helper functions
```

## Scripts

- `npm run dev` — Start development server
- `npm run build` — Type-check and build for production
- `npm run lint` — Run TypeScript type checking
