// Runs after every full build of the site (`post-render` in _quarto.yml).
//
// Quarto builds a post marked `draft: true` as an empty page, but it still copies the figures
// drawn by the post's Python code into the site, where anyone could open them. This script
// deletes everything a draft leaves in the built site, the empty page included.
//
// The local preview (`--profile preview`) is meant to show drafts, so there it does nothing.
// If this script fails, Quarto stops, and `quarto publish` uploads nothing.
//
// It runs in the Deno that comes with Quarto and needs nothing else installed.

const site = Deno.env.get("QUARTO_PROJECT_OUTPUT_DIR") ?? "_site";
const fullBuild = Deno.env.get("QUARTO_PROJECT_RENDER_ALL") === "1";
const showsDrafts = (Deno.env.get("QUARTO_PROFILE") ?? "").split(/[\s,]+/).includes("preview");

// All files under `dir` with this ending. Folders starting with "_" or "." are never published.
async function* find(dir: string, ending: string): AsyncGenerator<string> {
  for await (const entry of Deno.readDir(dir)) {
    const path = `${dir}/${entry.name}`;
    if (entry.isDirectory && !/^[._]|^site_libs$/.test(entry.name)) yield* find(path, ending);
    else if (entry.isFile && entry.name.endsWith(ending)) yield path;
  }
}

function saysDraft(source: string): boolean {
  const header = source.match(/^\uFEFF?\s*---[ \t]*\r?\n([\s\S]*?)\r?\n(?:---|\.\.\.)[ \t]*(?:\r?\n|$)/);
  return header !== null && /^draft:[ \t]*true[ \t]*(#.*)?$/im.test(header[1]);
}

const isEmpty = (html: string) => /<html[^>]*>\s*<\/html>\s*$/i.test(html);

async function remove(path: string) {
  try {
    await Deno.remove(`${site}/${path}`, { recursive: true });
  } catch (error) {
    if (!(error instanceof Deno.errors.NotFound)) throw error;
  }
}

if (fullBuild && !showsDrafts) {
  // Pages are named without their ending, for example "posts/2027-01-05-example/index".
  const drafts = new Set<string>();
  const published: string[] = [];

  for await (const path of find(".", ".qmd")) {
    if (saysDraft(await Deno.readTextFile(path))) drafts.add(path.slice("./".length, -".qmd".length));
  }
  for await (const path of find(site, ".html")) {
    const page = path.slice(site.length + 1, -".html".length);
    if (drafts.has(page)) continue;
    if (isEmpty(await Deno.readTextFile(path))) drafts.add(page);
    else published.push(page);
  }

  for (const page of drafts) {
    // A post has a folder of its own, so the whole folder goes. If a published page shares
    // the folder, only the draft's own page and figures go.
    const folder = page.slice(0, page.lastIndexOf("/") + 1);
    const shared = folder === "" || published.some((other) => other.startsWith(folder));
    if (shared) {
      await remove(`${page}.html`);
      await remove(`${page}_files`);
    } else {
      await remove(folder);
    }
    console.log(`Draft left out of the site: ${page}.qmd`);
  }
}
