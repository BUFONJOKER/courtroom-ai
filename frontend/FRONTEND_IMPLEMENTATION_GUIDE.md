# Frontend Implementation Guide

This document maps the frontend's current files to the code intended to be
added as Courtroom AI is implemented. Several files are starter placeholders;
planned functions and behavior below describe future work, not functionality
that is already complete.

## Next.js routes and layouts

| File | Planned responsibility and code |
| --- | --- |
| `src/app/layout.tsx` | Define the root HTML document, global providers, metadata, fonts, and global styles. Keep route-independent providers here and avoid putting page-specific business logic in the root layout. |
| `src/app/page.tsx` | Implement the public landing page and route users to sign-in or the authenticated application. |
| `src/app/(auth)/login/page.tsx` | Build the login form, validation, pending/error states, and submission through the authentication service. Add registration/reset-password screens alongside it if those flows are approved. |
| `src/app/(dashboard)/layout.tsx` | Implement the authenticated application shell, navigation, current-user loading, and access/redirect handling. Share the shell across dashboard routes. |
| `src/app/(dashboard)/chat/page.tsx` | Compose chat feature components and hooks. Load the selected conversation, render messages/citations, submit messages, and expose loading, streaming, retry, and error states. |
| `src/app/(dashboard)/documents/page.tsx` | Compose document upload/list/status components. Support progress, processing states, empty/error states, and authorized deletion. |
| `src/app/api/chat/route.ts` | Implement the Next.js Backend-for-Frontend chat handler. Validate request shape and session, forward authorized requests to FastAPI using server-only credentials/config, and relay streamed responses while preserving upstream status and errors. The current placeholder response must be replaced before production use. |

## Shared UI and feature modules

| File | Planned responsibility and code |
| --- | --- |
| `src/components/ui/index.ts` | Export reusable accessible primitives such as buttons, inputs, dialogs, badges, and loading indicators once they are implemented. Prefer individual component files as the UI set grows. |
| `src/components/shared/index.ts` | Export application-wide components such as navigation, page headers, error boundaries, and empty/loading states. Keep domain-specific components in their feature folder. |
| `src/features/chat/types.ts` | Define frontend types for chat messages, conversations, citations, API results, and stream events. Keep types consistent with the FastAPI response contract. |
| `src/features/chat/components/index.ts` | Export chat UI components such as `ChatWindow`, `MessageList`, `MessageItem`, `MessageComposer`, `CitationList`, and conversation navigation. Handle accessible keyboard and screen-reader interactions. |
| `src/features/chat/hooks/index.ts` | Export hooks such as `useConversation()` and `useSendMessage()` for loading history, sending messages, tracking streaming state, and exposing recoverable errors. |
| `src/features/chat/services/index.ts` | Export API functions such as `listConversations()`, `getConversation()`, and `sendMessage()`; use the BFF route and parse streaming responses without exposing provider secrets. |
| `src/features/documents/components/index.ts` | Export document upload, list/table, status, and delete-confirmation components with clear progress and error feedback. |
| `src/features/documents/hooks/index.ts` | Export hooks such as `useDocuments()` and `useUploadDocument()` for list refresh, upload progress, and processing status. |
| `src/features/documents/services/index.ts` | Export API functions such as `listDocuments()`, `uploadDocument()`, and `deleteDocument()` that call the authenticated BFF/API path and normalize errors. |

## Shared frontend helpers

| File | Planned responsibility and functions |
| --- | --- |
| `src/lib/api-client.ts` | Implement typed server/client request helpers, URL construction, JSON parsing, and consistent error conversion. Keep server-only secrets out of client bundles; use the Next.js BFF for authenticated backend calls. |
| `src/lib/auth.ts` | Implement authentication session lookup, sign-in/sign-out actions, and authorization helpers using the chosen auth mechanism. Keep tokens in secure server-managed cookies rather than browser storage. |
| `src/lib/env.ts` | Validate required environment variables at startup/build time and distinguish public `NEXT_PUBLIC_*` values from server-only settings. Fail clearly when required configuration is missing. |
| `src/lib/utils.ts` | Add small shared helpers such as class-name composition, date/byte formatting, and safe display utilities. Avoid turning this file into a catch-all for feature logic. |
| `src/contexts/index.ts` | Export React contexts/providers only for genuinely shared client state that cannot be handled more simply through server components or feature hooks. Define provider and context hooks with explicit missing-provider errors. |
| `src/hooks/index.ts` | Export generic reusable hooks that are not tied to chat or documents; keep feature-specific hooks with their features. |
| `src/types/index.ts` | Export shared frontend types such as authenticated user and common API error shapes. Feature-specific API types should stay close to their feature. |
| `src/proxy.ts` | Implement the Next.js request proxy/middleware behavior appropriate to the installed Next.js version, such as redirecting unauthenticated dashboard requests and adding safe routing headers. Avoid treating this as a substitute for backend authorization. |

## Public assets and frontend configuration

| File or directory | Planned responsibility and code |
| --- | --- |
| `public/` | Store static assets such as the application icon, logo, and public illustrations. Do not place private user documents here. |
| `package.json` | Define Next.js scripts and runtime/development dependencies. Pin or manage versions through the package manager and add libraries only when needed. |
| `pnpm-lock.yaml` | Lock the frontend dependency graph; generate/update it with pnpm after package changes. |
| `next.config.ts` | Configure Next.js build/runtime options, image handling, and narrowly scoped security headers as required. Keep secrets out of this file. |
| `tsconfig.json` | Configure strict TypeScript checks, module resolution, and the `@/*` source alias. Keep application types strict rather than weakening checks to silence errors. |
| `biome.json` | Configure consistent formatting and lint rules for TypeScript, TSX, and JSON. |
| `.env.example` | List expected public and server-only environment variable names with harmless local values. Never commit actual credentials. |
| `Dockerfile` | Build and serve the frontend reproducibly with the selected Node/pnpm versions; use a production build and deployment-safe runtime settings. |

## Expected request flow

For authenticated chat, the intended flow is:

1. A page/component calls a chat feature hook.
2. The hook calls a typed function in `src/features/chat/services/`.
3. That service calls the Next.js handler in `src/app/api/chat/route.ts`.
4. The handler validates the session and forwards the request to FastAPI.
5. FastAPI performs authorization, orchestration, and AI-provider work.
6. The handler relays the response; the hook updates the UI and exposes errors.

The browser should not receive backend credentials or AI-provider API keys.
