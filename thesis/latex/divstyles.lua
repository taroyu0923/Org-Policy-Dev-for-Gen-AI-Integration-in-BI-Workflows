-- Wrap custom-style divs in LaTeX environments; drop the References heading and refs div
local envs = {TabCaption = 'tabcaption', TabNote = 'tabnote', RQItem = 'rqitem'}
-- figure image + caption: one unbreakable block (macros open and close a minipage)
local macros = {FigImage = {'\\figimagestart', '\\figimageend'},
                FigCaption = {'\\figcaptionstart', '\\figcaptionend'}}
function Div(el)
  local cs = el.attributes['custom-style']
  if cs and envs[cs] then
    local out = {pandoc.RawBlock('latex', '\\begin{' .. envs[cs] .. '}')}
    for _, b in ipairs(el.content) do table.insert(out, b) end
    table.insert(out, pandoc.RawBlock('latex', '\\end{' .. envs[cs] .. '}'))
    return out
  end
  if cs and macros[cs] then
    local out = {pandoc.RawBlock('latex', macros[cs][1])}
    for _, b in ipairs(el.content) do table.insert(out, b) end
    table.insert(out, pandoc.RawBlock('latex', macros[cs][2]))
    return out
  end
  if el.identifier == 'refs' then return {} end
end
function Header(el)
  if pandoc.utils.stringify(el) == 'References' then return {} end
end
