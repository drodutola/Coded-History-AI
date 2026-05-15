# VideoVault

VideoVault is a full-stack app for saving and playing videos from URLs when the user owns the content, has permission, or the content is openly licensed.

The app does **not** bypass DRM, paywalls, login systems, or platform protections. It only downloads direct video file URLs such as `MP4`, `WebM`, `MOV`, and `M4V`. YouTube links are never downloaded; they can only be saved as bookmarks and played through embedded playback.

## Tech Stack

- Frontend: React with Vite
- Backend: Node.js with Express
- Database: SQLite via `sql.js`
- Storage: Local file system

## Project Structure

```text
.
├── frontend/            # React/Vite UI
├── backend/             # Express API and direct-file downloader
├── database/            # SQLite setup and schema
├── storage/videos/      # Downloaded video files, created at runtime
├── package.json         # Root scripts
└── .env.example         # Environment variable template
```

## Environment Variables

Copy `.env.example` to `.env` if you want to customize settings:

```bash
PORT=3000
CLIENT_ORIGIN=http://localhost:5173
DATABASE_PATH=./database/videovault.sqlite
VIDEO_STORAGE_DIR=./storage/videos
MAX_VIDEO_SIZE_MB=250
REQUEST_TIMEOUT_MS=30000
```

## Install

```bash
npm install
```

## Run Frontend And Backend In Development

```bash
npm run dev
```

- Frontend: `http://localhost:5173`
- Backend: `http://localhost:3000`

## Production-Style Run

```bash
npm run build
npm start
```

Open `http://localhost:3000`.

## API

### `POST /download`

Downloads a permitted direct video file URL only.

```json
{
  "url": "https://example.com/video.mp4",
  "hasPermission": true
}
```

### `POST /bookmarks`

Saves a YouTube bookmark for embedded playback. It does not download the video.

```json
{
  "url": "https://www.youtube.com/watch?v=VIDEO_ID",
  "hasPermission": true
}
```

### `GET /videos`

Lists downloaded videos and saved bookmarks. Supports optional `search`, `sort`, and `type` query parameters.

### `DELETE /videos/:id`

Deletes a video metadata row and removes the local file when the item is a direct download.

## Run On Replit

1. Import the project into Replit.
2. Open the Shell.
3. Run:

```bash
npm install
npm run build
npm start
```

The app runs on port `3000`. The included `.replit` file uses the same production-style command.

## Supported Download URLs

VideoVault downloads only direct video file links:

```text
https://example.com/my-video.mp4
https://example.com/clip.webm
https://example.com/movie.mov
```

Unsupported links show a clear error instead of trying to extract or bypass protected content.
