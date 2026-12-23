local boxes = {
  keypoints = { env = "keypoints", title = "核心要点" },
  formula = { env = "formula", title = "公式与定理" },
  method = { env = "method", title = "方法与步骤" },
  example = { env = "example", title = "例题精讲" },
  caution = { env = "caution", title = "易错提醒" },
  note = { env = "note", title = "延伸说明" },
}

local function plain_title(attr_title, fallback)
  if attr_title and attr_title ~= "" then
    return attr_title
  end
  return fallback
end

function Div(el)
  for _, class in ipairs(el.classes) do
    local b = boxes[class]
    if b then
      local title = plain_title(el.attributes["title"], b.title)
      local out = pandoc.List()
      out:insert(pandoc.RawBlock("latex", "\\begin{" .. b.env .. "}{" .. title .. "}"))
      out:extend(el.content)
      out:insert(pandoc.RawBlock("latex", "\\end{" .. b.env .. "}"))
      return out
    end
  end
  return nil
end

function Header(el)
  if el.level == 1 then
    local text = pandoc.utils.stringify(el.content)
    local mode = os.getenv("CHEM_DOCMODE") or "chapter"
    if mode == "front" or mode == "appendix" then
      local raw = table.concat({
        "\\phantomsection",
        "\\chapter*{" .. text .. "}",
        "\\addcontentsline{toc}{chapter}{" .. text .. "}",
        "\\markboth{" .. text .. "}{" .. text .. "}",
      }, "\n")
      return pandoc.RawBlock("latex", raw)
    end
    local clean = text:gsub("^第[一二三四五六七八九十百零〇0-9]+章%s*", "")
    return pandoc.RawBlock("latex", "\\chapter{" .. clean .. "}")
  end
  if el.level >= 2 and el.level <= 4 then
    local text = pandoc.utils.stringify(el.content)
    local cmds = { "section", "subsection", "subsubsection" }
    return pandoc.RawBlock("latex", "\\" .. cmds[el.level - 1] .. "{" .. text .. "}")
  end
  return nil
end

function Image(el)
  if el.src:match("%.svg$") then
    el.src = el.src:gsub("figures/svg/", "figures/pdf/"):gsub("%.svg$", ".pdf")
  end
  el.attributes["width"] = "96%"
  return el
end
