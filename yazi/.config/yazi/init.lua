local downloads = Url(os.getenv("HOME") .. "/Downloads")

ps.sub("ind-sort", function(sort)
	local in_downloads = cx.active.current.cwd == downloads
	if in_downloads then
		sort.by = "btime"
		sort.reverse = true
		sort.dir_first = false
	else
		sort.by = rt.mgr.sort_by
		sort.reverse = rt.mgr.sort_reverse
		sort.dir_first = rt.mgr.sort_dir_first
	end
	return sort
end)

function Linemode:size_and_mtime()
	local time = math.floor(self._file.cha.mtime or 0)
	if time == 0 then
		time = ""
	elseif os.date("%Y", time) == os.date("%Y") then
		time = os.date("%b %d %H:%M", time)
	else
		time = os.date("%b %d  %Y", time)
	end

	local size = self._file:size()
	return string.format("%s %s", size and ya.readable_size(size) or "-", time)
end
