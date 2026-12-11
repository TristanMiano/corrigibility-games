-- Preserve image descriptions while using the Markdown's full caption only once.
function Blocks(blocks)
  local out = pandoc.List()
  local index = 1
  while index <= #blocks do
    local current = blocks[index]
    local following = blocks[index + 1]
    if current.t == 'Figure' and following and following.t == 'Para'
        and #following.content == 1 and following.content[1].t == 'Emph' then
      local words = following.content[1].content
      if #words >= 5 and words[1].text == 'Figure' and words[2].t == 'Space'
          and words[3].t == 'Str' and words[3].text:match('^%d+%.$') then
        local description = {}
        for k = 5, #words do table.insert(description, words[k]) end
        current.caption.long = {pandoc.Plain(description)}
        index = index + 1
      end
    end
    out:insert(current)
    index = index + 1
  end
  return out
end

-- The exposition has two types of table, numeric comparisons and a reading guide.
function Table(t)
  if #t.colspecs == 3 then
    t.colspecs = {{'AlignLeft', .48}, {'AlignRight', .26}, {'AlignRight', .26}}
  elseif #t.colspecs == 2 then
    t.colspecs = {{'AlignLeft', .38}, {'AlignLeft', .62}}
  end
  return t
end
