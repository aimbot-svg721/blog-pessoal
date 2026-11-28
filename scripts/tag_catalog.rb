#!/usr/bin/env ruby
# frozen_string_literal: true

require 'date'
require 'did_you_mean'
require 'optparse'
require 'yaml'

ROOT = File.expand_path('..', __dir__)
TAXONOMY = File.join(ROOT, 'data/tag_taxonomy.yml')
CONTENT_GLOB = File.join(ROOT, 'content/[0-9][0-9][0-9][0-9]/[0-9][0-9]/[0-9][0-9]/*/index{,.en}.md')

def normalize(value)
  value.to_s.unicode_normalize(:nfkd).gsub(/\p{Mn}/, '').downcase.gsub(/[^a-z0-9]+/, ' ').strip
end

def taxonomy
  @taxonomy ||= YAML.safe_load_file(TAXONOMY).fetch('tags')
end

def entries
  taxonomy.map do |id, item|
    { id: id, pt: item.fetch('pt'), en: item.fetch('en'),
      description: item.fetch('description'), aliases: Array(item['aliases']),
      kind: item.fetch('kind', 'topic') }
  end
end

def tag_map(language)
  entries.to_h { |entry| [entry.fetch(language.to_sym), entry] }
end

def tags_in(path)
  source = File.read(path)
  front = source.match(/\A(?:\+\+\+|---)\s*\r?\n(.*?)\r?\n(?:\+\+\+|---)\s*\r?\n/m)
  raise "#{path}: front matter ausente ou inválido" unless front

  block = front[1]
  array = block.match(/^(?:tags\s*=|tags:)\s*\[([^\]]*)\]/m)
  return array[1].scan(/["']([^"']+)["']/).flatten if array

  yaml_tags = block.match(/^tags:\s*\r?\n((?:[ \t]+-.*\r?\n?)*)/m)
  return [] unless yaml_tags

  yaml_tags[1].scan(/^\s*-\s*["']?([^"'\r\n]+?)["']?\s*$/).flatten
end

def published?(path)
  source = File.read(path)
  front = source.match(/\A(?:\+\+\+|---)\s*\r?\n(.*?)\r?\n(?:\+\+\+|---)\s*\r?\n/m)
  return false unless front
  return false if front[1].match?(/^draft\s*=\s*true\s*$/i) || front[1].match?(/^draft:\s*true\s*$/i)

  date = front[1][/^date\s*(?:=|:)\s*['"]?([^\s'"]+)/, 1]
  date && Date.parse(date) <= Date.today
rescue Date::Error
  false
end

def search(query)
  q = normalize(query)
  matches = entries.filter_map do |entry|
    fields = [entry[:id], entry[:pt], entry[:en], entry[:description], *entry[:aliases]].map { |v| normalize(v) }
    score = (fields.include?(q) ? 100 : 0) + (fields.any? { |f| f.include?(q) } ? 30 : 0)
    [score, entry] if score.positive?
  end
  matches.sort_by { |score, e| [-score, e[:pt]] }.first(15).each do |_score, e|
    puts "#{e[:pt]} -> #{e[:en]} | #{e[:description]}"
  end
end

def check
  failures = []
  Dir.glob(CONTENT_GLOB).sort.each do |path|
    next unless published?(path)
    lang = path.end_with?('.en.md') ? 'en' : 'pt'
    allowed = tag_map(lang)
    tags = tags_in(path)
    tags.each do |tag|
      next if allowed.key?(tag)
      suggestions = DidYouMean::SpellChecker.new(dictionary: allowed.keys).correct(tag).first(3)
      failures << "#{path}: tag desconhecida em #{lang}: #{tag}#{suggestions.empty? ? '' : " (sugestões: #{suggestions.join(', ')})"}"
    end
    failures << "#{path}: artigo publicado sem tags" if tags.empty?
  end
  if failures.empty?
    puts "Taxonomia válida: todos os artigos publicados usam tags canônicas."
    true
  else
    warn failures.join("\n")
    false
  end
end

def write_catalog(path)
  lines = ["# Catálogo de tags", "", "Gerado de `data/tag_taxonomy.yml`. Edite a taxonomia, não este arquivo.", "",
           "Antes de criar uma tag, procure uma existente:", "", "```bash",
           "./scripts/tag_catalog.rb --search \"assunto do artigo\"", "```", ""]
  entries.group_by { |e| e[:kind] }.sort.each do |kind, group|
    lines << "## #{kind == 'event' ? 'Eventos e olimpíadas' : 'Assuntos'}"
    lines << ""
    lines << "| Português | English | Descrição |"
    lines << "|---|---|---|"
    group.each { |e| lines << "| `#{e[:pt]}` | `#{e[:en]}` | #{e[:description]} |" }
    lines << ""
  end
  File.write(path, lines.join("\n"))
  puts "Catálogo gerado em #{path}"
end

options = {}
OptionParser.new do |parser|
  parser.banner = "Uso: ruby scripts/tag_catalog.rb [--search TERMO] [--check] [--write CAMINHO]"
  parser.on('--search QUERY') { |v| options[:search] = v }
  parser.on('--check') { options[:check] = true }
  parser.on('--write PATH') { |v| options[:write] = v }
end.parse!

search(options[:search]) if options[:search]
exit(check ? 0 : 1) if options[:check]
write_catalog(File.expand_path(options[:write], ROOT)) if options[:write]
