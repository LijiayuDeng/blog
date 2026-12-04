-- Closing line with the place and date of writing, e.g.
--   Canberra, Australia · 4 December 2026
-- It is added to every page whose metadata has `location`. posts/_metadata.yml sets
-- the default for all posts; a post written elsewhere sets its own `location`, and
-- `location: ""` leaves the line out.

local months = {
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December"
}

local function text(value)
  if value == nil then return nil end
  local s = pandoc.utils.stringify(value)
  if s == "" then return nil end
  return s
end

function Pandoc(doc)
  local place = text(doc.meta.location)
  if not place then return nil end

  local line = place
  local date = text(doc.meta.date)
  if date then
    -- The date may arrive as 2026-12-04 or already written out; handle both.
    local y, m, d = date:match("^(%d%d%d%d)-(%d%d)-(%d%d)")
    if y then
      date = tonumber(d) .. " " .. months[tonumber(m)] .. " " .. y
    end
    line = place .. " · " .. date
  end

  doc.blocks:insert(pandoc.Div(
    { pandoc.Para({ pandoc.Str(line) }) },
    pandoc.Attr("", { "post-dateline" })
  ))
  return doc
end
